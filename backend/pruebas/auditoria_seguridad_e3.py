"""E3, bloque 5.2. Exclusivo para entorno local con datos ficticios.
Genera dos clientes y un pedido/pago de prueba; no limpia datos ni reinicia servicios.
C02: altera solo la fecha de expiracion de una sesion nueva, identificada por hash e ID.
C03/M06: compara huellas de documentos Mongo antes/despues de operaciones prohibidas.
"""
import hashlib
import json
import os
import runpy
import secrets
import subprocess
import uuid
from datetime import datetime, timezone
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[2]
API = 'http://127.0.0.1:8000/api'
RUN = str(uuid.uuid4())
OUT = ROOT / 'docs/evaluacion/evidencias' / f'run_seguridad_{RUN}.json'
results = []
context = {}
tokens = []
client = httpx.Client(timeout=20, trust_env=False)
CONTAINER = 'mongo-audit'

# Servicio independiente para consultas de auditoria.
# Los datos de control entran por stdin. No imprime documentos, hashes ni secretos.
MONGO_CODE = '''
import sys,json,os,hashlib
from datetime import datetime,timezone,timedelta
from pymongo import MongoClient
from bson import json_util
p=json.load(sys.stdin)
db=MongoClient(os.environ['MONGO_URL'],serverSelectionTimeoutMS=3000)['tokyo_noodles_eval2']
if p['action']=='expire':
    q={'token_hash':p['hash'],'user_id':p['user_id'],'expires_at':{'$gt':datetime.now(timezone.utc)}}
    r=db.auth_sessions.update_one(q,{'$set':{'expires_at':datetime.now(timezone.utc)-timedelta(seconds=5)}})
    print(json.dumps({'matched':r.matched_count,'modified':r.modified_count}))
else:
    out={}
    for name,query in [('orders',{'id':p['order']}),('payments',{'order_id':p['order']}),('products',{'id':p['product']})]:
        rows=list(db[name].find(query).sort('_id',1))
        out[name]={'count':len(rows),'sha256':hashlib.sha256(json_util.dumps(rows,sort_keys=True).encode()).hexdigest()}
    print(json.dumps(out))
'''

DIRECT_CODE = '''
import sys,json,httpx
p=json.load(sys.stdin)
r=httpx.get('http://orders:9002/orders/'+p['order'],headers={'X-Authenticated-Client':p['user_id'],'X-Authenticated-Roles':'admin','X-Operacion':p['op']},timeout=10)
print(json.dumps({'status':r.status_code,'op':r.headers.get('X-Operacion')}))
'''


def remote(code, data):
    p = subprocess.run(['docker','compose','--profile','auditoria','exec','-T',CONTAINER,'python','-c',code],
                       input=json.dumps(data),text=True,capture_output=True,timeout=35,cwd=ROOT)

    # Diagnostico de consulta interna
    if p.returncode:
        errors = p.stderr.lower()
        category = "Error no clasificado"

        for marker, label in [
            ("not authorized", "Permisos insuficientes"),
            ("unauthorized", "Permisos insuficientes"),
            ("authentication failed", "Autenticacion incorrecta"),
            ("serverselectiontimeouterror", "MongoDB no disponible"),
            ("no such container", "Contenedor inexistente"),
            ("is not running", "Contenedor detenido"),
            ("modulenotfounderror", "Dependencia ausente"),
            ("operationfailure", "Operacion MongoDB rechazada")
        ]:
            if marker in errors:
                category = label
                break

        print("Diagnostico Docker:", category)
        print("Contenedor:", p.args[6])
        print("Codigo:", p.returncode)

    if p.returncode:
        raise RuntimeError('Fallo de consulta interna Docker; codigo '+str(p.returncode))
    return json.loads(p.stdout)


def call(method, path, token=None, **kw):
    op = str(uuid.uuid4())
    headers = {'X-Operacion':op}
    if token:
        headers['Authorization'] = 'Bearer '+token
    return client.request(method, API+path, headers=headers, **kw)


def add(id_, name, ok, r=None, detail=None, state=None):
    state = state or ('APROBADA' if ok else 'FALLIDA')
    x = {'id':id_,'descripcion':name,'estado':state,
         'http':r.status_code if r is not None else None,
         'operacion_id':r.headers.get('X-Operacion') if r is not None else None,
         'observacion':detail}
    results.append(x)
    print(f'[{state}] {id_} {name} HTTP={x["http"]} {detail or ""}')


def require(r, status, name):
    if r.status_code != status:
        raise RuntimeError(f'Precondicion {name}: HTTP {r.status_code}, esperado {status}')
    return r.json()


def main():
    suite = runpy.run_path(str(ROOT/'backend/pruebas/pruebas_ampliadas_e3.py'))
    suite['client'].close()
    users = []
    for label in ('A','B'):
        profile = suite['unique_profile']()
        reg = call('POST','/auth/register',json=profile)
        uid = require(reg,201,'registro '+label)['user_id']
        login = call('POST','/auth/login',json={'username':profile['username'],'password':profile['password']})
        profile['password'] = ''
        token = require(login,200,'login '+label)['access_token']
        tokens.append(token)
        me = require(call('GET','/auth/me',token),200,'identidad '+label)
        if me.get('user_id') != uid or 'user' not in me.get('roles',[]) or any(x in me.get('roles',[]) for x in ('admin','staff')):
            raise RuntimeError('Identidad/rol inesperado')
        users.append((uid,token))
        context['cliente_'+label]={'id':uid,'usuario':profile['username'],'registro_op':reg.headers.get('X-Operacion'),'login_op':login.headers.get('X-Operacion')}
    (a,ta),(b,tb)=users
    assert a!=b
    order = require(call('POST','/orders',ta,json={'codigo_compra':str(uuid.uuid4()),'modalidad':'retiro','items':[{'product_id':'1','quantity':1}]}),201,'pedido A')
    oid=order['id']
    pay=require(call('POST','/payments',ta,json={'order_id':oid}),201,'pago A')
    pid=pay['id']
    context.update(pedido=oid,pago=pid)
    # ID de producto numerico inexistente, no altera catalogo preexistente.
    prod=str(100000000+secrets.randbelow(900000000))
    params={'action':'snapshot','order':oid,'product':prod}
    before=remote(MONGO_CODE,params)
    if before['orders']['count']!=1 or before['payments']['count']!=1 or before['products']['count']!=0:
        raise RuntimeError('Precondiciones Mongo incorrectas')
    context['producto_control']=prod
    context['antes']=before
    checks=[
        ('C03a','B no consulta pedido de A','GET',f'/orders/{oid}',tb,None),
        ('C03b','B no anula pedido de A','POST',f'/orders/{oid}/cancel',tb,{'motivo':'Prueba negativa de auditoria'}),
        ('C03c','B no consulta pago de A','GET',f'/payments/{pid}',tb,None),
        ('C03d','B no crea pago de pedido A','POST','/payments',tb,{'order_id':oid}),
        ('M06a','A no cambia estado administrativo','PUT',f'/orders/{oid}/status',ta,{'estado':'en_preparacion'}),
        ('M06b','A no confirma pago simulado','POST',f'/payments/{pid}/test-confirm',ta,{}),
        ('M06c','A no crea producto administrativo','POST','/products',ta,{'id':prod,'nombre':'Producto ficticio auditoria','descripcion':'Control negativo','precio':1000,'imagen':'demo.png','categoria':'Prueba','available':True}),
    ]
    for id_,name,method,path,token,payload in checks:
        r=call(method,path,token,**({'json':payload} if payload is not None else {}))
        add(id_,name,r.status_code==403,r,{'esperado':403})
    query='query($id:ID!){resumenPedido(id:$id){id estado total}}'
    r=call('POST','/graphql',tb,json={'query':query,'variables':{'id':oid}})
    data=r.json()
    denied=r.status_code==200 and bool(data.get('errors')) and not (data.get('data') or {}).get('resumenPedido')
    add('C03e','GraphQL no expone pedido ajeno',denied,r,{'errors':bool(data.get('errors')),'datos_expuestos':bool((data.get('data') or {}).get('resumenPedido'))})
    op=str(uuid.uuid4())
    direct=remote(DIRECT_CODE,{'order':oid,'user_id':a,'op':op})
    add('C03f','Orders directo sin secreto interno',direct['status']==403,detail={'esperado':403,'http':direct['status'],'operacion_id':direct.get('op')})
    after=remote(MONGO_CODE,params)
    context['despues']=after
    add('C03g','Sin cambios indebidos en Mongo',before==after,detail={'documentos_identicos':before==after,'producto_inexistente':after['products']['count']==0})
    # No toca otras sesiones: solo la de B, creada en este RUN.
    r=call('GET','/auth/me',tb)
    if r.status_code!=200:
        add('C02','Expiracion controlada',False,r,{'motivo':'Token de B no activo antes de inducir expiracion'},state='BLOQUEADA')
        return
    expired=remote(MONGO_CODE,{'action':'expire','hash':hashlib.sha256(tb.encode()).hexdigest(),'user_id':b})
    if expired!={'matched':1,'modified':1}:
        add('C02','Expiracion controlada',False,detail=expired,state='BLOQUEADA')
        return
    r=call('GET','/auth/me',tb)
    control=call('GET','/auth/me',ta)
    add('C02','Token B expirado; A permanece activo',r.status_code==401 and control.status_code==200,r,{'antes_B':200,'sesion_modificada':1,'esperado_B':401,'control_A':control.status_code,'control_A_op':control.headers.get('X-Operacion'),'metodo':'fecha de expiracion inducida en Mongo; no espera natural de 15 min'})


if __name__=='__main__':
    try:
        main()
    except Exception as exc:
        # No volcar respuestas o variables sensibles.
        add('PRECONDICION','Ejecucion interrumpida',False,detail={'tipo':type(exc).__name__},state='BLOQUEADA')
    finally:
        for token in tokens:
            try:
                call('POST','/auth/logout',token,json={})
            except httpx.HTTPError:
                pass
        tokens.clear()
        client.close()
        OUT.parent.mkdir(parents=True,exist_ok=True)
        summary={s:sum(x['estado']==s for x in results) for s in ('APROBADA','FALLIDA','BLOQUEADA')}
        OUT.write_text(json.dumps({'run_id':RUN,'fecha_utc':datetime.now(timezone.utc).isoformat(),'alcance':'Controles negativos HTTP y Mongo en entorno local; solo datos ficticios','contexto':context,'resultados':results,'conteos':summary},ensure_ascii=False,indent=2),encoding='utf-8')
        print('\nResumen:',summary)
        print('Evidencia:',OUT.relative_to(ROOT))
    raise SystemExit(0 if len(results)==11 and all(x['estado']=='APROBADA' for x in results) else 1)

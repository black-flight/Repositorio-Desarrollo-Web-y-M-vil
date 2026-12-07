"""E3 5.3: HTTP real y lecturas independientes Mongo; exclusivamente local/DEMO.
Crea un cliente ficticio, pedidos de control y un pago; no borra datos.
No guarda tokens, claves, códigos DEMO ni coordenadas de la tienda.
"""
import json
import runpy
import subprocess
import uuid
from datetime import datetime, timezone
from pathlib import Path
import httpx

ROOT = Path(__file__).resolve().parents[2]
RUN = str(uuid.uuid4())
OUT = ROOT / 'docs/evaluacion/evidencias' / f'run_limites_{RUN}.json'
API = 'http://127.0.0.1:8000/api'
CONTAINER = 'mongo-audit'
results, context = [], {}
client = httpx.Client(timeout=20, trust_env=False)
token = None

MONGO = '''
import json,sys,os
from pymongo import MongoClient
p=json.load(sys.stdin)
db=MongoClient(os.environ['MONGO_URL'],serverSelectionTimeoutMS=3000)['tokyo_noodles_eval2']
if p['action']=='registration':
    print(json.dumps({'usuarios':db.auth_users.count_documents({'username':p['username']}),'clientes':db.clients.count_documents({'$or':[{'correo':p['correo']},{'run':p['run']}]})}))
elif p['action']=='orders':
    q={'client_id':p['uid']}
    rows=list(db.orders.find(q,{'_id':0,'id':1,'codigo_compra':1,'total':1,'estado':1,'delivery_distance_km':1}).sort('id',1))
    pays=list(db.payments.find(q,{'_id':0,'id':1,'order_id':1}).sort('id',1))
    print(json.dumps({'orders':rows,'payments':pays}))
elif p['action']=='email':
    c=db.clients.find_one({'id':p['uid']}) or {}
    v=db.email_verifications.find_one({'client_id':p['uid']}) or {}
    print(json.dumps({'demo':c.get('correo_verificacion_demo',False),'externa':c.get('correo_verificado',False),'usado':v.get('usado',False),'modo':v.get('modo')}))
'''

def remote(code, data=None, container=CONTAINER):
    p = subprocess.run(['docker','compose','--profile','auditoria','exec','-T',container,'python','-c',code],input=json.dumps(data or {}),text=True,capture_output=True,timeout=35,cwd=ROOT)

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

    if p.returncode: raise RuntimeError('Consulta Docker fallida')
    return json.loads(p.stdout)

def call(method,path,auth=False,**kwargs):
    h={'X-Operacion':str(uuid.uuid4())}
    if auth: h['Authorization']='Bearer '+token
    return client.request(method,API+path,headers=h,**kwargs)

def add(id_,name,ok,r=None,detail=None,state=None):
    x={'id':id_,'descripcion':name,'estado':state or ('APROBADA' if ok else 'FALLIDA'),'http':r.status_code if r is not None else None,'operacion_id':r.headers.get('X-Operacion') if r is not None else None,'observacion':detail}
    results.append(x)
    print(f'[{x["estado"]}] {id_} {name} HTTP={x["http"]} {detail or ""}')

def require(r,status,name):
    if r.status_code!=status: raise RuntimeError(f'{name}: HTTP {r.status_code}, esperado {status}')
    return r.json()

def main():
    global token
    demo=remote("import os,json; print(json.dumps(not os.getenv('EMAIL_API_URL','').strip() and not os.getenv('EMAIL_API_KEY','').strip() and os.getenv('EMAIL_DEMO_MODE','1')=='1'))",container='clients')
    if demo is not True: raise RuntimeError('Correo no configurado como DEMO; no se crea cliente')
    # Lee exclusivamente las tres variables de cobertura del contenedor activo.
    cfg=remote("import os,json; print(json.dumps([float(os.environ['DELIVERY_STORE_LAT']),float(os.environ['DELIVERY_STORE_LON']),float(os.getenv('DELIVERY_RADIUS_KM','3'))]))",container='orders')
    lat,lon,radio=cfg
    if radio!=3: raise RuntimeError('Radio activo distinto de 3 km')
    suite=runpy.run_path(str(ROOT/'backend/pruebas/pruebas_ampliadas_e3.py'))
    suite['client'].close()
    profile=suite['unique_profile']()
    q={k:profile[k] for k in ('username','correo','run')}
    context['usuario_ficticio']=q['username']
    before=remote(MONGO,{'action':'registration',**q})
    if before!={'usuarios':0,'clientes':0}: raise RuntimeError('Cuenta de prueba no unica')
    r=call('POST','/auth/register',json={**profile,'comuna':'A'})
    after=remote(MONGO,{'action':'registration',**q})
    add('L01','Registro invalido sin inserciones',r.status_code==422 and before==after,r,{'antes':before,'despues':after,'campo':'comuna'})
    if before!=after: raise RuntimeError('Registro invalido modifico datos; se detiene')
    r=call('POST','/auth/register',json=profile)
    reg=require(r,201,'registro corregido'); uid=reg['user_id']
    context['cliente_id']=uid
    after=remote(MONGO,{'action':'registration',**q})
    add('L02','Registro corregido persistido en Auth y Clients',after=={'usuarios':1,'clientes':1},r,after)
    r=call('POST','/auth/login',json={'username':profile['username'],'password':profile['password']})
    profile['password']=''
    token=require(r,200,'login')['access_token']
    context['login_op']=r.headers.get('X-Operacion')
    p={'action':'orders','uid':uid}
    initial=remote(MONGO,p)
    if initial!={'orders':[],'payments':[]}: raise RuntimeError('Estado inicial no vacio')
    # Usa la formula de distancia del servicio: delta latitud * 111.2.
    # Dos entradas a un metro de cada lado, evitando ambiguedad flotante exacta.
    direction=1 if lat<=0 else -1
    order={'codigo_compra':str(uuid.uuid4()),'modalidad':'delivery','direccion':'Domicilio ficticio auditoria','items':[{'product_id':'1','quantity':1}],'latitude':lat+direction*3.001/111.2,'longitude':lon}
    r=call('POST','/orders',True,json=order)
    after=remote(MONGO,p)
    add('L03','Delivery 3.001 km rechazado sin pedido ni pago',r.status_code==422 and after==initial,r,{'distancia_km_objetivo':3.001,'sin_inserciones':after==initial,'codigo_compra':order['codigo_compra']})
    order={**order,'codigo_compra':str(uuid.uuid4()),'latitude':lat+direction*2.999/111.2}
    r=call('POST','/orders',True,json=order)
    if r.status_code!=201:
        add('L04','Delivery 2.999 km aceptado',False,r,{'esperado':201}); return
    accepted=r.json(); oid=accepted['id']; context['pedido']=oid
    after=remote(MONGO,p)
    matches=[x for x in after['orders'] if x['id']==oid and x['codigo_compra']==order['codigo_compra'] and x.get('delivery_distance_km')==2.999 and x['total']==accepted['total']]
    add('L04','Delivery 2.999 km aceptado y persistido',len(matches)==1 and len(after['orders'])==1 and not after['payments'],r,{'distancia_mongo':matches[0]['delivery_distance_km'] if matches else None,'pedido':oid,'documentos':len(after['orders']),'total':accepted['total']})
    r=call('POST','/orders',True,json=order)
    after_retry=remote(MONGO,p)
    add('L05','Reintento conserva exactamente un pedido',r.status_code==200 and r.json().get('id')==oid and after_retry==after,r,{'documentos':len(after_retry['orders']),'sin_cambios':after_retry==after})
    r=call('POST','/payments',True,json={'order_id':oid})
    pay=require(r,201,'pago'); pid=pay['id']; context['pago']=pid
    after_pay=remote(MONGO,p)
    r=call('POST','/payments',True,json={'order_id':oid})
    after_pay_retry=remote(MONGO,p)
    add('L06','Reintento conserva exactamente un pago',r.status_code in (200,201) and r.json().get('id')==pid and after_pay_retry==after_pay and after_pay['payments']==[{'id':pid,'order_id':oid}],r,{'pago':pid,'documentos':len(after_pay_retry['payments']),'sin_cambios':after_pay_retry==after_pay})
    # Reutiliza codigo DEMO devuelto por registro, sin mostrarlo ni persistirlo.
    email=reg.get('verificacion_correo') or {}
    code=email.get('codigo_demo')
    if email.get('modo')!='demo' or not code:
        add('L07','Persistencia correo DEMO',False,detail={'motivo':'Registro no devolvio codigo DEMO; no se intenta correo externo'},state='BLOQUEADA'); return
    r=call('POST',f'/clients/{uid}/email/verify',True,json={'codigo':code})
    code=None
    flags=remote(MONGO,{'action':'email','uid':uid})
    add('L07','Validacion DEMO persistida, sin verificacion externa',r.status_code==200 and r.json().get('estado')=='codigo_demo_validado_sin_verificacion_externa' and r.json().get('correo_verificado') is False and flags=={'demo':True,'externa':False,'usado':True,'modo':'demo'},r,flags)

if __name__=='__main__':
    try: main()
    except Exception as exc:
        add('PRECONDICION','Ejecucion interrumpida',False,detail={'tipo':type(exc).__name__},state='BLOQUEADA')
    finally:
        if token:
            try: call('POST','/auth/logout',True,json={})
            except httpx.HTTPError: pass
        client.close()
        OUT.parent.mkdir(parents=True,exist_ok=True)
        counts={s:sum(x['estado']==s for x in results) for s in ('APROBADA','FALLIDA','BLOQUEADA')}
        OUT.write_text(json.dumps({'run_id':RUN,'fecha_utc':datetime.now(timezone.utc).isoformat(),'alcance':'HTTP real y Mongo; entorno local, datos ficticios','contexto':context,'resultados':results,'conteos':counts},ensure_ascii=False,indent=2),encoding='utf-8')
        print('Resumen:',counts);print('Evidencia:',OUT.relative_to(ROOT))
    raise SystemExit(0 if len(results)==7 and all(x['estado']=='APROBADA' for x in results) else 1)

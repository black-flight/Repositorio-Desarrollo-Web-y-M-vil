"""E3 5.4: fallo controlado de broker local, recuperacion y contraste de reporte.
Usa datos ficticios. No borra datos ni cambia configuracion. Restablece broker en finally.
"""
import getpass
import json
import runpy
import subprocess
import time
import uuid
from datetime import datetime, timezone
from pathlib import Path
import httpx
import auditoria_limites_e3 as h

ROOT=h.ROOT
RUN=str(uuid.uuid4())
OUT=ROOT/'docs/evaluacion/evidencias'/f'run_recuperacion_{RUN}.json'
BROKER='activemq'
MONGO='''
import json,sys,os
from pymongo import MongoClient
p=json.load(sys.stdin)
db=MongoClient(os.environ['MONGO_URL'],serverSelectionTimeoutMS=3000)['tokyo_noodles_eval2']
if p['action']=='event':
 o=db.orders.find_one({'id':p['oid']}) or {}
 a=db.payments.find_one({'id':p['pid']}) or {}
 ev=list(db.events_consumed.find({'event_id':'ORDER_PAID:'+p['oid']},{'_id':0,'event_id':1,'event_type':1,'order_id':1,'operacion_id':1}))
 print(json.dumps({'pedido_estado':o.get('estado'),'pago_estado':a.get('estado'),'event_status':o.get('event_status'),'event_published':o.get('event_published'),'total':o.get('total'),'eventos':ev}))
else:
 estados=['pagado','en_preparacion','listo','en_reparto','entregado','anulacion_solicitada']
 filas=list(db.orders.find({'fecha':{'$gte':p['desde'],'$lt':p['fin']},'estado':{'$in':estados}},{'_id':0,'estado':1,'total':1}))
 d={}
 for row in filas:
  r=d.setdefault(row['estado'],{'cantidad_pedidos':0,'monto_clp':0});r['cantidad_pedidos']+=1;r['monto_clp']+=row['total']
 print(json.dumps({'cantidad_pedidos':len(filas),'monto_total_clp':sum(x['total'] for x in filas),'ventas_por_estado':d}))
'''

def docker(*args):
 if not args or args[-1] != BROKER:
  raise RuntimeError('Servicio Docker inesperado')

 lookup = subprocess.run(
  ['docker','compose','ps','-a','-q',BROKER],
  capture_output=True,
  text=True,
  timeout=60,
  cwd=ROOT
 )

 identifiers = lookup.stdout.strip().splitlines()

 if lookup.returncode or len(identifiers) != 1:
  raise RuntimeError('No se pudo identificar ActiveMQ')

 p = subprocess.run(
  ['docker',*args[:-1],identifiers[0]],
  capture_output=True,
  text=True,
  timeout=60,
  cwd=ROOT
 )

 if p.returncode:
  raise RuntimeError('Docker: '+args[0]+' fallo')

 return p.stdout.strip()


def running():return docker('inspect','--format','{{.State.Running}}',BROKER)=='true'

def main():
 from datetime import timedelta
 admin=user=None; stopped=False
 try:
  if not running():raise RuntimeError('Broker debe iniciar activo')
  demo=h.remote("import os,json; print(json.dumps(not os.getenv('EMAIL_API_URL','').strip() and not os.getenv('EMAIL_API_KEY','').strip() and os.getenv('EMAIL_DEMO_MODE','1')=='1'))",container='clients')
  if not demo:raise RuntimeError('Se requiere correo DEMO')
  r=h.call('POST','/auth/login',json={'username':'ernesto','password':getpass.getpass('Contrasena admin ernesto: ')})
  admin=h.require(r,200,'login admin')['access_token']
  s=runpy.run_path(str(ROOT/'backend/pruebas/pruebas_ampliadas_e3.py'));s['client'].close();p=s['unique_profile']()
  h.require(h.call('POST','/auth/register',json=p),201,'registro')
  user=h.require(h.call('POST','/auth/login',json={'username':p['username'],'password':p['password']}),200,'login cliente')['access_token'];p['password']=''
  h.token=user
  oid=h.require(h.call('POST','/orders',True,json={'codigo_compra':str(uuid.uuid4()),'modalidad':'retiro','items':[{'product_id':'1','quantity':1}]}),201,'pedido')['id']
  pid=h.require(h.call('POST','/payments',True,json={'order_id':oid}),201,'pago')['id']
  h.context.update(pedido=oid,pago=pid)
  q={'action':'event','oid':oid,'pid':pid};before=h.remote(MONGO,q)
  if before['pedido_estado']!='pendiente_pago' or before['pago_estado']!='pendiente' or before['eventos']:raise RuntimeError('Estado inicial inesperado')
  h.token=admin
  stopped=True;docker('stop',BROKER)
  if running():raise RuntimeError('Broker no detenido')
  h.context['broker_detenido']=True
  r=h.call('POST',f'/payments/{pid}/test-confirm',True,json={})
  after=h.remote(MONGO,q)
  h.add('F01','Broker detenido: pago conservado y evento fallido',r.status_code==200 and after['pedido_estado']=='pagado' and after['pago_estado']=='pagado' and after['event_status']=='fallido' and after['event_published'] is False and not after['eventos'],r,{'antes':before,'despues':after})
  docker('start',BROKER);stopped=False
  # Esperar disponibilidad real de TCP desde Orders antes de reintentar.
  probe="import socket,os,json\ntry:\n s=socket.create_connection((os.getenv('ACTIVEMQ_HOST','activemq'),int(os.getenv('ACTIVEMQ_PORT','61613'))),2);s.close();print('true')\nexcept OSError: print('false')"
  for _ in range(25):
   if h.remote(probe,container='orders'):break
   time.sleep(2)
  else:raise RuntimeError('Broker TCP no disponible; revisar estado')
  if after['pedido_estado']!='pagado' or after['pago_estado']!='pagado' or after['event_status']!='fallido':raise RuntimeError('No se cumple precondicion de reintento')
  r=h.call('POST',f'/orders/{oid}/publish-event',True,json={})
  recovered=h.remote(MONGO,q)
  for _ in range(25):
   if recovered['eventos']:break
   time.sleep(2);recovered=h.remote(MONGO,q)
  h.add('F02','Broker recuperado y evento consumido',r.status_code==200 and recovered['pedido_estado']=='pagado' and recovered['pago_estado']=='pagado' and recovered['event_published'] is True and len(recovered['eventos'])==1 and recovered['eventos'][0]['operacion_id']==r.headers.get('X-Operacion') and recovered['eventos'][0]['event_type']=='order.paid',r,recovered)
  r=h.call('POST',f'/orders/{oid}/publish-event',True,json={});again=h.remote(MONGO,q)
  h.add('F03','Reintento posterior no duplica evento',r.status_code==200 and len(again['eventos'])==1 and again==recovered,r,again)
  today=datetime.now(timezone.utc).date();desde=today.replace(day=1).isoformat();hasta=today.isoformat();fin=(today+timedelta(days=1)).isoformat()
  r=h.call('GET',f'/orders/reporte-ventas?desde={desde}&hasta={hasta}',True)
  db=h.remote(MONGO,{'action':'report','desde':desde,'fin':fin});api=r.json() if r.status_code==200 else {};observado={k:api.get(k) for k in db}
  h.add('F04','Reporte contrastado con lectura Mongo independiente',r.status_code==200 and observado==db,r,{'desde':desde,'hasta':hasta,'api':observado,'mongo':db})
 finally:
  if stopped:
   try:
    if not running():docker('start',BROKER)
   except Exception:print('ATENCION: ejecutar docker compose start '+BROKER)
  try:h.context['broker_activo_final']=running()
  except Exception:h.context['broker_activo_final']=False
  for token in (user,admin):
   if token:
    try:h.token=token;h.call('POST','/auth/logout',True,json={})
    except Exception:pass

if __name__=='__main__':
 try:main()
 except Exception as e:h.add('PRECONDICION','Ejecucion interrumpida',False,detail={'tipo':type(e).__name__,'motivo':str(e) if isinstance(e,RuntimeError) else 'Revisar entorno'},state='BLOQUEADA')
 finally:
  h.client.close();counts={s:sum(x['estado']==s for x in h.results) for s in ('APROBADA','FALLIDA','BLOQUEADA')}
  OUT.parent.mkdir(parents=True,exist_ok=True);OUT.write_text(json.dumps({'run_id':RUN,'fecha_utc':datetime.now(timezone.utc).isoformat(),'contexto':h.context,'resultados':h.results,'conteos':counts},ensure_ascii=False,indent=2),encoding='utf-8');print('Resumen:',counts);print('Evidencia:',OUT.relative_to(ROOT));print('Broker activo:',h.context.get('broker_activo_final'))
 raise SystemExit(0 if len(h.results)==4 and all(x['estado']=='APROBADA' for x in h.results) and h.context.get('broker_activo_final') else 1)

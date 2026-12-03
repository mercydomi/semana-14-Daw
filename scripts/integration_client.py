import argparse
import sys
import uuid
import requests

def main():
 parser=argparse.ArgumentParser()
 parser.add_argument('--auth',default='http://localhost:8001')
 parser.add_argument('--catalog',default='http://localhost:8002')
 parser.add_argument('--rate-limit',action='store_true',help='Ejecuta una prueba acotada de 429')
 parser.add_argument('--outage-compose',action='store_true',help='Pausa Auth de Compose temporalmente')
 args=parser.parse_args(); session=requests.Session(); rid=str(uuid.uuid4()); headers={'X-Request-ID':rid}
 def call(method,url,expected,**kwargs):
  timeout=kwargs.pop('timeout',10)
  response=session.request(method,url,timeout=timeout,**kwargs)
  print(f'{method} {url}: {response.status_code} (esperado {expected})')
  if response.status_code != expected: raise RuntimeError('Estado inesperado')
  return response
 user='integration_'+uuid.uuid4().hex[:12]; password=uuid.uuid4().hex
 for base in (args.auth,args.catalog):
  call('GET',base+'/health/',200); call('GET',base+'/metrics/',200)
 call('POST',args.auth+'/api/auth/register/',201,json={'username':user,'password':password},headers=headers)
 token=call('POST',args.auth+'/api/auth/login/',200,json={'username':user,'password':password},headers=headers).json()['token']
 headers['Authorization']='Bearer '+token
 call('GET',args.auth+'/api/auth/me/',200,headers=headers)
 category=call('POST',args.catalog+'/api/categories/',201,json={'name':user},headers=headers).json()['id']
 product=call('POST',args.catalog+'/api/products/',201,json={'name':'Producto prueba','price':'10.00','stock':2,'category':category},headers=headers).json()['id']
 r=call('GET',args.catalog+'/api/products/',200,headers=headers)
 if r.headers.get('X-Request-ID') != rid: raise RuntimeError('X-Request-ID no coincide')
 call('PATCH',f'{args.catalog}/api/products/{product}/',200,json={'stock':3},headers=headers)
 call('DELETE',f'{args.catalog}/api/products/{product}/',204,headers=headers)
 call('DELETE',f'{args.catalog}/api/categories/{category}/',204,headers=headers)
 call('GET',args.catalog+'/api/products/',401)
 call('GET',args.catalog+'/api/products/',401,headers={'Authorization':'Bearer invalid'})
 if args.outage_compose:
  import subprocess, time
  try:
   subprocess.run(['docker','compose','pause','auth-service'],check=True)
   start=time.monotonic(); call('GET',args.catalog+'/api/products/',503,headers=headers,timeout=25)
   print('503 segundos:',round(time.monotonic()-start,2))
  finally:
   subprocess.run(['docker','compose','unpause','auth-service'],check=True)
  call('GET',args.catalog+'/api/products/',200,headers=headers)
 if args.rate_limit:
  for _ in range(100):
   response=session.post(args.auth+'/api/auth/login/',json={'username':'missing-rate-test','password':'invalid'},timeout=10)
   if response.status_code==429: break
  if response.status_code!=429: raise RuntimeError('No se obtuvo 429 en 100 solicitudes')
  print('Rate limiting: 429 comprobado')
 print('Integración completada; escenarios opcionales ejecutados según los argumentos indicados.')

if __name__=='__main__':
 try: main()
 except (requests.RequestException,RuntimeError,KeyError,ValueError) as exc:
  print(f'Error de integración: {exc}',file=sys.stderr); sys.exit(1)

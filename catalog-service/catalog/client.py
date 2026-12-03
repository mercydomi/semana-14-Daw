import json, logging, subprocess, sys, time
from pathlib import Path
from django.conf import settings
log=logging.getLogger('catalog.auth_client')
class AuthClient:
 def validate(self,token,request_id):
  payload=json.dumps({'url':settings.AUTH_SERVICE_URL+'/api/auth/validate/','token':token,'request_id':request_id})
  for attempt in range(1,5):
   try:
    log.warning('auth attempt=%s request_id=%s',attempt,request_id)
    result=subprocess.run([sys.executable,str(Path(__file__).with_name('request_worker.py'))],input=payload,text=True,capture_output=True,timeout=3,check=True)
    data=json.loads(result.stdout)
    if data['status'] not in (429,500,502,503,504): return AuthResponse(data['status'],data['body'])
   except (subprocess.SubprocessError,ValueError,OSError) as exc:
    log.warning('auth failure attempt=%s request_id=%s error=%s',attempt,request_id,type(exc).__name__)
   if attempt<4:
    delay=0 if attempt==1 else 0.5*(2**(attempt-1))
    log.warning('auth retry request_id=%s delay=%s',request_id,delay); time.sleep(delay)
  raise ConnectionError('Auth service unavailable')
class AuthResponse:
 def __init__(self,status,body): self.status_code,self.body=status,body
 def json(self): return self.body

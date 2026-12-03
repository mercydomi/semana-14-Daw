import collections, statistics, subprocess, threading, time, uuid
import requests

auth='http://auth.localtest.me:18080'; catalog='http://catalog.localtest.me:18080'
s=requests.Session(); name='scale_'+uuid.uuid4().hex[:12]; password=uuid.uuid4().hex
r=s.post(auth+'/api/auth/register/',json={'username':name,'password':password},timeout=10); r.raise_for_status()
token=s.post(auth+'/api/auth/login/',json={'username':name,'password':password},timeout=10).json()['token']
results=[]; stop=threading.Event()
def probe():
 while not stop.is_set():
  start=time.monotonic()
  try: status=s.get(catalog+'/api/products/',headers={'Authorization':'Bearer '+token,'Connection':'close'},timeout=20).status_code
  except requests.RequestException: status='error'
  results.append((status,time.monotonic()-start)); time.sleep(.2)
thread=threading.Thread(target=probe); thread.start(); time.sleep(3); start=time.monotonic()
try:
 subprocess.run(['kubectl','--context','semana14','-n','semana14','scale','deployment/catalog-service','--replicas=3'],check=True)
 subprocess.run(['kubectl','--context','semana14','-n','semana14','rollout','status','deployment/catalog-service','--timeout=120s'],check=True)
 duration=time.monotonic()-start; time.sleep(3)
finally:
 stop.set(); thread.join()
counts=collections.Counter(status for status,_ in results); times=[elapsed for _,elapsed in results]
print('scale_seconds',round(duration,2),'requests',len(results),'statuses',dict(counts),'mean_ms',round(statistics.mean(times)*1000,2),'max_ms',round(max(times)*1000,2))
raise SystemExit(0 if results and all(status==200 for status,_ in results) else 1)

import time,uuid,logging
from prometheus_client import Counter,Histogram
REQUESTS=Counter('http_requests_total','HTTP requests',['service','method','status']); LATENCY=Histogram('http_request_duration_seconds','HTTP latency',['service']); log=logging.getLogger('request')
class RequestMetricsMiddleware:
 def __init__(self,get_response): self.get_response=get_response
 def __call__(self,request):
  request.request_id=request.headers.get('X-Request-ID',str(uuid.uuid4())); start=time.monotonic(); response=self.get_response(request); response['X-Request-ID']=request.request_id; REQUESTS.labels('catalog',request.method,response.status_code).inc(); LATENCY.labels('catalog').observe(time.monotonic()-start); log.info('request_id=%s path=%s status=%s',request.request_id,request.path,response.status_code); return response

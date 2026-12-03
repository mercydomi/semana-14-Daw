"""Bound DNS and HTTP together by running one request in a subprocess."""
import json,sys
import requests
data=json.load(sys.stdin)
with requests.Session() as session:
 response=session.get(data['url'],headers={'Authorization':'Bearer '+data['token'],'X-Request-ID':data['request_id']},timeout=(3,3))
 try: body=response.json()
 except ValueError: body={}
 print(json.dumps({'status':response.status_code,'body':body}))

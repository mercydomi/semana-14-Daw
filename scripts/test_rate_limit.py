import collections
import requests

counts=collections.Counter()
session=requests.Session()
for i in range(80):
 response=session.post('http://localhost:8001/api/auth/login/',json={'username':'missing-test-user','password':'invalid-password'},timeout=10)
 counts[response.status_code]+=1
 if response.status_code==429: break
print(dict(counts))
raise SystemExit(0 if counts[429] else 1)

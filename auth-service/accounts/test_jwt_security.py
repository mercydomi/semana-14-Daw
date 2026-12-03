from datetime import datetime, timedelta, timezone
import jwt
from django.conf import settings
from django.test import TestCase, override_settings
from rest_framework.test import APIClient

@override_settings(JWT_SECRET='test-only-key-with-at-least-48-bytes-long-for-security-testing')
class JWTSecurityTests(TestCase):
 def test_token_validation_cases(self):
  c=APIClient(); now=datetime.now(timezone.utc)
  claims={'sub':'1','username':'test','is_staff':False,'iat':now,'exp':now+timedelta(minutes=1)}
  good=jwt.encode(claims,settings.JWT_SECRET,algorithm='HS256')
  expired=jwt.encode({**claims,'exp':now-timedelta(seconds=1)},settings.JWT_SECRET,algorithm='HS256')
  wrong=jwt.encode(claims,'another-long-secret-at-least-32-bytes',algorithm='HS256')
  algorithm=jwt.encode(claims,settings.JWT_SECRET,algorithm='HS384')
  altered=good[:-1]+('A' if good[-1]!='A' else 'B')
  for token,status in [(good,200),(expired,401),(wrong,401),(algorithm,401),(altered,401)]:
   with self.subTest(status=status,token_type=token[:5]):
    self.assertEqual(c.get('/api/auth/validate/',HTTP_AUTHORIZATION='Bearer '+token).status_code,status)

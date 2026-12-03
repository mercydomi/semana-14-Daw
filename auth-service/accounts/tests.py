from django.test import TestCase, override_settings
from rest_framework.test import APIClient
@override_settings(JWT_SECRET='test-only-key-with-at-least-48-bytes-long-for-security-testing')
class AuthTests(TestCase):
 def test_register_login_validate(self):
  c=APIClient(); r=c.post('/api/auth/register/',{'username':'alice','password':'supersecret'},format='json'); self.assertEqual(r.status_code,201)
  r=c.post('/api/auth/login/',{'username':'alice','password':'supersecret'},format='json'); self.assertEqual(r.status_code,200)
  self.assertEqual(c.get('/api/auth/validate/',HTTP_AUTHORIZATION='Bearer '+r.data['token']).status_code,200)

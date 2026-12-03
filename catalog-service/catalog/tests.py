from unittest.mock import patch
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Category
class CatalogTests(TestCase):
 @patch('catalog.authentication.AuthClient.validate')
 def test_product_crud_auth(self,mock):
  mock.return_value=type('Response',(),{'status_code':200,'json':lambda self:{'claims':{'sub':'1','username':'alice'}}})()
  c=APIClient(); category=Category.objects.create(name='A'); r=c.post('/api/products/',{'name':'P','price':'5.5','stock':1,'category':category.id},format='json',HTTP_AUTHORIZATION='Bearer token'); self.assertEqual(r.status_code,201)

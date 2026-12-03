from rest_framework.authentication import BaseAuthentication
from rest_framework.exceptions import AuthenticationFailed, APIException
from .client import AuthClient
class AuthenticationServiceUnavailable(APIException):
 status_code=503
 default_detail='Servicio de autenticación no disponible.'
 default_code='auth_service_unavailable'
class RemoteJWTAuthentication(BaseAuthentication):
 def authenticate(self,request):
  value=request.headers.get('Authorization','')
  if not value.startswith('Bearer '): return None
  try: response=AuthClient().validate(value[7:],getattr(request,'request_id',''))
  except Exception: raise AuthenticationServiceUnavailable()
  if response.status_code in (429,503): raise AuthenticationServiceUnavailable()
  if response.status_code!=200: raise AuthenticationFailed('Token inválido o expirado.')
  claims=response.json()['claims']; return (type('RemoteUser',(),{'is_authenticated':True,'id':claims['sub'],'pk':claims['sub'],'username':claims['username'],'is_staff':claims.get('is_staff',False)})(),claims)
 def authenticate_header(self,request): return 'Bearer'

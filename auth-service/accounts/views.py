from datetime import datetime, timedelta, timezone
import jwt
from django.conf import settings
from django.contrib.auth import authenticate, get_user_model
from django.db import connection
from django.http import JsonResponse, HttpResponse
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
User=get_user_model()
def issue(user):
 now=datetime.now(timezone.utc); return jwt.encode({'sub':str(user.id),'username':user.username,'is_staff':user.is_staff,'iat':now,'exp':now+timedelta(minutes=settings.JWT_EXP_MINUTES)},settings.JWT_SECRET,algorithm=settings.JWT_ALGORITHM)
def decode(request):
 header=request.headers.get('Authorization',''); token=header.removeprefix('Bearer ').strip()
 if not token: raise jwt.InvalidTokenError('Bearer token required')
 return jwt.decode(token,settings.JWT_SECRET,algorithms=[settings.JWT_ALGORITHM])
class RegisterView(APIView):
 def post(self,request):
  username=request.data.get('username',''); password=request.data.get('password','')
  if len(username)<3 or len(password)<8: return Response({'detail':'Usuario mínimo 3 y contraseña mínimo 8 caracteres.'},status=400)
  if User.objects.filter(username=username).exists(): return Response({'detail':'Usuario ya existe.'},status=409)
  user=User.objects.create_user(username=username,password=password,email=request.data.get('email','')); return Response({'token':issue(user)},status=201)
class LoginView(APIView):
 def post(self,request):
  user=authenticate(username=request.data.get('username'),password=request.data.get('password'))
  return Response({'detail':'Credenciales inválidas.'},status=401) if not user else Response({'token':issue(user),'token_type':'Bearer','expires_in':settings.JWT_EXP_MINUTES*60})
class ValidateView(APIView):
 def get(self,request):
  try: return Response({'valid':True,'claims':decode(request)})
  except jwt.ExpiredSignatureError: return Response({'valid':False,'detail':'Token expirado'},status=401)
  except jwt.InvalidTokenError: return Response({'valid':False,'detail':'Token inválido'},status=401)
class MeView(APIView):
 def get(self,request):
  try: c=decode(request); return Response({'id':c['sub'],'username':c['username'],'is_staff':c['is_staff']})
  except jwt.InvalidTokenError: return Response({'detail':'No autorizado'},status=401)
def live(request): return JsonResponse({'status':'healthy','service':'auth'})
def ready(request):
 try: connection.ensure_connection(); return JsonResponse({'status':'healthy','database':'available'})
 except Exception: return JsonResponse({'status':'unhealthy','database':'unavailable'},status=503)
def metrics(request): return HttpResponse(generate_latest(),content_type=CONTENT_TYPE_LATEST)

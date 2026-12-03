import os
from pathlib import Path
BASE_DIR=Path(__file__).resolve().parent.parent
SECRET_KEY=os.getenv('DJANGO_SECRET_KEY','unsafe-development-key')
DEBUG=os.getenv('DEBUG','false').lower()=='true'
ALLOWED_HOSTS=['*']
INSTALLED_APPS=['django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles','rest_framework','accounts']
MIDDLEWARE=['django.middleware.security.SecurityMiddleware','django.contrib.sessions.middleware.SessionMiddleware','django.middleware.common.CommonMiddleware','django.middleware.csrf.CsrfViewMiddleware','django.contrib.auth.middleware.AuthenticationMiddleware','accounts.middleware.RequestMetricsMiddleware']
ROOT_URLCONF='config.urls'; WSGI_APPLICATION='config.wsgi.application'
DATABASES={'default': {'ENGINE':'django.db.backends.postgresql','NAME':os.getenv('DB_NAME','authdb'),'USER':os.getenv('POSTGRES_USER','appuser'),'PASSWORD':os.getenv('POSTGRES_PASSWORD','change-me-db-password'),'HOST':os.getenv('DB_HOST','localhost'),'PORT':os.getenv('DB_PORT','5432')}}
if os.getenv('USE_SQLITE')=='1': DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
AUTH_PASSWORD_VALIDATORS=[]; LANGUAGE_CODE='es'; TIME_ZONE='America/Lima'; USE_TZ=True; DEFAULT_AUTO_FIELD='django.db.models.BigAutoField'
REST_FRAMEWORK={'DEFAULT_RENDERER_CLASSES':['rest_framework.renderers.JSONRenderer'],'DEFAULT_THROTTLE_CLASSES':['rest_framework.throttling.AnonRateThrottle'],'DEFAULT_THROTTLE_RATES':{'anon':'30/minute'}}
JWT_SECRET=os.getenv('JWT_SECRET',SECRET_KEY); JWT_ALGORITHM='HS256'; JWT_EXP_MINUTES=int(os.getenv('JWT_EXP_MINUTES','30'))

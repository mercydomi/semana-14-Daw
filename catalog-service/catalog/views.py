from django.db import connection
from django.http import JsonResponse,HttpResponse
from django.conf import settings
from prometheus_client import generate_latest,CONTENT_TYPE_LATEST
from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Category,Product
from .serializers import CategorySerializer,ProductSerializer
class CategoryViewSet(viewsets.ModelViewSet): queryset=Category.objects.all().order_by('name'); serializer_class=CategorySerializer
class ProductViewSet(viewsets.ModelViewSet): queryset=Product.objects.select_related('category').all().order_by('name'); serializer_class=ProductSerializer
def live(request): return JsonResponse({'status':'healthy','service':'catalog'})
def ready(request):
 try:
  connection.ensure_connection()
  return JsonResponse({'status':'healthy','database':'available','auth_service':'configured'})
 except Exception: return JsonResponse({'status':'unhealthy','database':'unavailable'},status=503)
def metrics(request): return HttpResponse(generate_latest(),content_type=CONTENT_TYPE_LATEST)

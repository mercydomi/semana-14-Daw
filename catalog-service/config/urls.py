from django.urls import path,include
from catalog import views
urlpatterns=[path('api/',include('catalog.urls')),path('health/',views.ready),path('health/live/',views.live),path('health/ready/',views.ready),path('metrics/',views.metrics)]

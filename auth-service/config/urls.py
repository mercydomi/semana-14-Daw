from django.urls import path
from accounts import views
urlpatterns=[path('api/auth/register/',views.RegisterView.as_view()),path('api/auth/login/',views.LoginView.as_view()),path('api/auth/validate/',views.ValidateView.as_view()),path('api/auth/me/',views.MeView.as_view()),path('health/',views.ready),path('health/live/',views.live),path('health/ready/',views.ready),path('metrics/',views.metrics)]

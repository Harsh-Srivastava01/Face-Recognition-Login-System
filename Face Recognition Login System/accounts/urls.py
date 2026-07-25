from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_page, name='register_page'),
    path('register-api/', views.register_user, name='register_api'),
    path('login/', views.login_page, name='login_page'),
    path('login-api/', views.login_user, name='login_api'),
]
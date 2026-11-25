from django.urls import path
from .views import login, signup

urlpatterns = [
    path('Auth/login/',login, name = 'login'),
    path('Auth/signup',signup, name = 'signup'),
]

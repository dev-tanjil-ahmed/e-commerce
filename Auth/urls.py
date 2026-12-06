from django.urls import path
from .views import login, signup, verify_otp

urlpatterns = [
    path('login/',login, name = 'login'),
    path('signup/',signup, name = 'signup'),
    path('verify_otp',verify_otp, name = 'verify_otp'),
]

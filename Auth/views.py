from django.shortcuts import render, redirect
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse
from .models import Login, Signup
import random

# Create your views here.
User = get_user_model()

def login(request):
    # if request.method == 'POST':
    #     username = request.POST.get('username')
    #     password = request.POST.get('password')
    #     log = Login.objects.create(username = username, password = password)
    #     log.save()
    return render(request, 'Auth/login.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        image = request.FILES.get('image')
        pass1 = request.POST.get('password1')
        pass2 = request.POST.get('password2')

        otp = random.randint(111111,999999)

    return render(request, 'Auth/signup.html')




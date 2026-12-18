
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, get_user_model, login as auth_login
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import login
import random
from . models import Profile
from django.contrib import messages
User = get_user_model()

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check empty fields
        if not all([username, password]):
            messages.error(request, 'All fields are required.')
            return redirect('login')

        # Authenticate user
        user = authenticate(request, username=username, password=password)
        if user is not None:
            messages.success(request, 'Login successful')
            auth_login(request, user)
            return redirect('Dashboard')  # Redirect to home page after successful login
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login')
    return render(request, 'Auth/login.html')


def signup(request):
    if request.method == 'POST':
        f_name = request.POST.get('first_name')
        l_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        pass1 = request.POST.get('password')
        pass2 = request.POST.get('c_password')

        # Check empty fields
        if not all([f_name, l_name, username, email, pass1, pass2]):
            messages.error(request, 'All fields are required.')
            return redirect('signup')

        # Check password
        if pass1 != pass2:
            messages.error(request, 'Password does not match.')
            return redirect('signup')

        # Check username
        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('signup')

        # Check email
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('signup')

        # Generate OTP
        otp = random.randint(111111, 999999)
        print(otp)


        # Create inactive user
        user = User.objects.create_user(
            username=username,
            first_name=f_name,
            last_name=l_name,
            email=email,
            password=pass1,
            is_active=True
        )
        user.save()

        # Create Profile
        profile = Profile.objects.create(
            user=user,
            otp=otp
        )
        profile.save()

        # Send OTP Email
        send_mail(
            subject='Naraz - Email Verification OTP',
            message=f'''
            Hello {username},

            Welcome to Naraz E-commerce.

            Your OTP verification code is: {otp}

            This OTP will expire in 5 minutes.

            Thank you.
            Naraz Team
            ''',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )
        return redirect('verify_otp')
    return render(request, 'Auth/signup.html')


def verify_otp(request):
    if request.method == 'POST':
        pro_otp = request.POST.get('otp')
        print(pro_otp)

        user = Profile.objects.get(otp = pro_otp)
        if user :
            user.is_verified = True
            user.save()
            return redirect('login')
    
    return render(request, 'Auth/otp_verification.html')

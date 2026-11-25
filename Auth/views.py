from django.shortcuts import render
from .models import Login, Signup
# Create your views here.
def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        log = Login.objects.create(username = username, password = password)
        log.save()
    return render(request, 'Auth/login.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        image = request.FILES.get('image')
        pass1 = request.POST.get('password1')
        pass2 = request.POST.get('password2')
        reg = Signup.objects.create(username = username,email = email,image = image, pass1 = pass1,pass2 = pass2, )
        reg.save()
    return render(request, 'Auth/signup.html')
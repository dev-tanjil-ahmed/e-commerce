from django.db import models
from django.contrib.auth import get_user_model
# Create your models here.
User = get_user_model()

class Login(models.Model):
    username = models.CharField(max_length= 30, unique=True)
    password = models.CharField(max_length= 50)
    def __str__(self):
        return self.username

class Signup(models.Model):
    first_name = models.CharField(max_length=30, null=True, blank= True)
    last_name = models.CharField(max_length=30, null=True, blank= True)
    username = models.CharField(max_length=30, unique= True)
    email = models.EmailField(max_length=30, unique= True)
    pass1 = models.CharField(max_length=50)
    pass2 = models.CharField(max_length=50)
    def __str__(self):
        return self.username

class Profile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    otp = models.CharField(max_length=6, null=True, blank= True)
    is_verified = models.BooleanField(default=False)
    def __str__(self):
        return self.user.username
    
from django.db import models

# Create your models here.
class Login(models.Model):
    username = models.CharField(max_length= 30, unique=True)
    password = models.CharField(max_length= 50)
    def __str__(self):
        return self.username

class Signup(models.Model):
    username = models.CharField(max_length=30, unique= True)
    email = models.EmailField(max_length=30, unique= True)
    image = models.ImageField(upload_to='Auth/',)
    pass1 = models.CharField(max_length=50)
    pass2 = models.CharField(max_length=50)
    def __str__(self):
        return self.username
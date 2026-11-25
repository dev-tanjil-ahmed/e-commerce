from django.db import models

class Category(models.Model):
    CATA = [
        ('Electronics', 'electronics'),
        ('Fashion', 'fashion'),
        ('Beauty', 'beauty'),
        ('Health', 'health'),
        ('Home Appliannces', 'home appliannces'),
        ('Food', 'food'),
        ('Furniture', 'furniture'),
        ('Sports', 'sports'),
        ('Toy', 'toy'),
        ('Vehicles', 'vehicles'),
    ]
    name = models.CharField(max_length=20, choices=CATA, default='fashion')

    def __str__(self):
        return self.name

class Product(models.Model):
    product_name = models.CharField(max_length=50)
    category     = models.ForeignKey(Category, on_delete=models.DO_NOTHING)
    price        = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    image        = models.ImageField(upload_to='product/', default='def.jpg')

    def __str__(self):
        return self.product_name

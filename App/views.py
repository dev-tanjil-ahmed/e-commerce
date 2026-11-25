from django.shortcuts import render
from . models import Product
# Create your views here.
def home(request):
    return render(request, 'Home/index.html')
def product(request):
    products = Product.objects.all()
    # name = pro1.product_name
    # price = pro1.price
    # image = pro1.image
    return render(request, 'Home/product.html',{'products': products})
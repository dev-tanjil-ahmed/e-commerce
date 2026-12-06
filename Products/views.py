from django.shortcuts import render
from App.models import Product

# Create your views here.
def product(request):
    products = Product.objects.all()
    return render(request, 'Products/product.html',{'products': products})
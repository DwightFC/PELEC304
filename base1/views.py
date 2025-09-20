from django.shortcuts import render
from .models import Product

def base1(request):
    products = Product.objects.all()
    return render(request, "first.html", {"products": products})

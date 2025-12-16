from django.shortcuts import render
from .models import Products
# Create your views here.

def homepage(request):

    products = Products.objects.all()
    context = {
        "firstname" : "Chugger",
        "lastname" : "Ezekiel",
        "products" : products,
    }
    return render(request, "classtemp/class.html", context)

def second(request):

    context = {
        "firstname" : "Great",
        "lastaname" : "emmanuel" 
    }



    return render(request, "classtemp/type.html", context) 
from django.shortcuts import render
from django.http import HttpResponse
from . models import Product
from math import ceil


def shop(request):
    products= Product.objects.all()
    allProds=[]
    catprods= Product.objects.values('cat', 'id')
    cats= {item["cat"] for item in catprods}
    for catt in cats:
        prod=Product.objects.filter(cat=catt)
        n = len(prod)
        nSlides = n // 4 + ceil((n / 4) - (n // 4))
        allProds.append([prod, range(1, nSlides), nSlides])

    params={'allProds':allProds }
    return render(request,"index.html", params)

def about(request):
    return render(request, "about.html")
    
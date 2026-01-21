from django.shortcuts import render

def cart_view(request):
    return render(request, "cart.html")

def checkout(request):
    return render(request, "checkout.html")


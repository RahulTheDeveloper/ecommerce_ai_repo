from django.shortcuts import render
from .models import Product
from .ml import recommend_products

def product_list(request):
    products = Product.objects.all()

    user_vector = [1, 0, 1]   # dummy user behavior
    product_vectors = [
        [1, 0, 1],
        [0, 1, 0],
        [1, 1, 0]
    ]

    scores = recommend_products(user_vector, product_vectors)

    recommended = products[:2]   # demo

    return render(request, "products.html", {
        "products": products,
        "recommended": recommended
    })

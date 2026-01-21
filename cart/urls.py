from django.urls import path
from .views import cart_view, checkout

urlpatterns = [
    path('', cart_view),
    path('checkout/', checkout),
]

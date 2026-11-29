from django.urls import path
from . import views

urlpatterns = [
    path("category/", views.category_page, name='category'),
    path("product/", views.product_page, name='product'),
    path("cart/", views.cart_page, name='cart'),
    path('add_cart/<int:product_id>', views.add_cart, name='add_card'),
]

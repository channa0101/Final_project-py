from django.shortcuts import render, redirect
from .models import products
from .models import category
from .models import cart,cartitem
# Create your views here.
def category_page(request):
    categories = category.objects.all()
    context = {'categories' : categories}
    return render(request, 'category.html', context)

def product_page(request):
    product = products.objects.filter(stock__gt=0)
    context ={ 'products': product}
    return render(request, 'product.html', context)

def _cart_id(request):
    cart = request.session.session_key
    if not cart:
        cart = request.session.create()
    return cart

def add_cart(request, product_id):
    product = products.objects.get(id=product_id)
    try:
        cart = cart.objects.get(cart_id=_cart_id(request))
    except cart.DoesNotExist:
        cart = cart.objects.create(
            cart_id = _cart_id(request)
        )
        cart.seve()

        try:
            cart_item = cartitem.objects.get(product=product, cart=cart)
            cart_item.qty += 1
            cart_item.save()
        except cartitem.DoesNotExist:
            cart_item = cartitem.objects.create(
                products = product,
                qty = 1,
                cart = cart,
            )
            cart_item.save()
        return redirect('cart')
    

def cart_page(requst):
    return render(requst, 'cart.html')

from django.contrib import admin
from .models import category
from .models import products
from .models import cart
from .models import cartitem
# Register your models here.

admin.site.register(category)
admin.site.register(products)
admin.site.register(cart)
admin.site.register(cartitem)

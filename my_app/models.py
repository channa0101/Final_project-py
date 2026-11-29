from django.db import models

# Create your models here.
class category(models.Model):
    name = models.CharField( max_length=50)
    descriptions = models.CharField(max_length=200)
    def __str__(self):
        return self.name

class products(models.Model):
    name = models.CharField(max_length=20)
    imag =models.ImageField(upload_to='products/', default='', blank=True)
    price = models.DecimalField(max_digits=12,decimal_places=2)
    des = models.CharField(max_length=300)
    stock = models.IntegerField()
    category = models.ForeignKey(category,on_delete=models.CASCADE)


class cart(models.Model):
    cart_id = models.CharField(max_length=50)
    date_add = models.DateField(auto_now_add=True)

class cartitem(models.Model):
    product = models.ForeignKey(products, on_delete=models.CASCADE)
    cart = models.ForeignKey(cart, on_delete=models.CASCADE)
    qty = models.IntegerField()
    active = models.BooleanField(default=True)


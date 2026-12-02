from django.db import models
import datetime
from django.contrib.auth.models import User
from django.db.models.signals import post_save

# ----- Categories of Product ----- #
class Category(models.Model):
    cat_name = models.CharField(max_length=50)

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['cat_name']

    def __str__(self):
        return self.cat_name

# ----- Customer Model ----- #
class Customer(models.Model):
    first_name = models.CharField(max_length=50, null=True, blank=False)
    last_name = models.CharField(max_length=50, null=True, blank=False)
    email = models.EmailField(max_length=11, null=True, blank=False)
    phone = models.CharField(max_length=50, null=True, blank=False)
    password = models.CharField(max_length=8, null=True, blank=False)

    class Meta:
        verbose_name = 'Customer'
        verbose_name_plural = 'Customers'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

# ----- Product Model ----- #
class Product(models.Model):
    product_name = models.CharField(max_length=50, null=True, blank=False)
    price = models.DecimalField(default=0, decimal_places=2, max_digits=10)
    description = models.TextField(max_length=250, blank=True, null=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    image = models.ImageField(upload_to='upload/product/')

    # ----- add sale stuff
    on_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=1, decimal_places=2, max_digits=10)
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    def __str__(self):
        return self.product_name

# ----- Order Model ----- #
class Order(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    address = models.CharField(max_length=100, null=True, blank=False, default='')
    phone = models.CharField(max_length=11, default='', null=True, blank=False)
    date = models.DateTimeField(default=datetime.datetime.today)
    status = models.BooleanField(default = False)

    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'

    def __str__(self):
        return self.product
    
# ----- Customer Profile Model ----- #
class Profile(models.Model):
    user  = models.OneToOneField(User, on_delete=models.CASCADE)
    date_modified = models.DateTimeField(User, auto_now=True)
    Phone = models.CharField(max_length=11, null=True, blank=False)
    address1 = models.CharField(max_length=100, null=True, blank=True)
    address2 = models.CharField(max_length=100, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)
    state = models.CharField(max_length=100, null=True, blank=True)
    zipcode = models.CharField(max_length=100, null=True, blank=True)
    country = models.CharField(max_length=100, null=True, blank=True)
    old_cart = models.CharField(max_length=100, null=True, blank=True)


    def __str__(self):
        return self.user.username

# ---- Create user profile when user by default ----- #
def create_profile(sender, instance, created, **kwargs):
    if created:
        user_profile = Profile(user=instance)
        user_profile.save()

# --- auto create profile when user is created
post_save.connect(create_profile,sender=User)
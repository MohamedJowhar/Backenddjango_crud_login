
from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class user(models.Model):
    full_name = models.CharField(max_length=200)
    username = models.CharField(max_length=150, unique=True)
    password = models.CharField(max_length=128)  # hashed password

    # Set password securely
    def set_password(self, raw_password):
        self.password = make_password(raw_password)
        self.save()

    # Check password during login
    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return self.username
    class Meta:
        db_table = 'user'  


class Address(models.Model):
    name = models.CharField(max_length=100)
    street = models.CharField(max_length=200)
    city = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name}, {self.street}, {self.city}"

    class Meta:
        db_table = 'address'   # ✅ table will be named "address" instead of "address_address"




# models.py


class Product(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.IntegerField()
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    class Meta:
        db_table = 'product'   # ✅ table will be named "product" instead of "address_product"

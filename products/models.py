from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2) # Stores prices like 999.00
    image = models.ImageField(upload_to='products/', blank=True, null=True) 
    stock = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True) # Checkbox to show/hide product
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
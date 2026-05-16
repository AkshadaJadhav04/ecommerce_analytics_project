from django.db import models

from customers.models import Customer
from products.models import product


# Create your models here.
class Order(models.Model):
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    )

    customer=models.ForeignKey(Customer,on_delete=models.CASCADE)
    order_date=models.DateField(auto_now_add=True)
    total_amount=models.DecimalField(decimal_places=2,max_digits=10)
    payment_method=models.CharField(max_length=120)
    order_status=models.CharField(max_length=120 , choices=STATUS_CHOICES)
    shipping_address=models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Order{self.id}"


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE
    )

    product = models.ForeignKey(
        product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField()

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):

        return f"{self.order} - {self.product}"
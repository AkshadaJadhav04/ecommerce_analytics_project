from django.db import models


class Customer(models.Model):

    customer_id = models.AutoField(primary_key=True)

    customer_name = models.CharField(max_length=120)

    customer_email = models.EmailField(unique=True)

    customer_phone = models.CharField(max_length=15)

    customer_city = models.CharField(max_length=100)

    customer_state = models.CharField(max_length=120)

    customer_country = models.CharField(max_length=120)

    customer_pincode = models.CharField(max_length=10)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer_name
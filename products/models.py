from django.db import models

# Create your models here.
class product(models.Model):
    product_name=models.CharField(max_length=100)
    category=models.CharField(max_length=100)
    price=models.DecimalField(decimal_places=2,max_digits=10)
    stock=models.IntegerField()
    brand= models.CharField(max_length=100)
    description=models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    cost_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    def __str__(self):
        return f"{self.product_name}"


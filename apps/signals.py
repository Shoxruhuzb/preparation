import time

from django.db.models.signals import pre_save
from django.dispatch import receiver
from django.core.exceptions import ValidationError
from .models import Order

@receiver(pre_save, sender=Order)
def reduce_product_stock(sender, instance, **kwargs):
    time.sleep(5)
    if instance.pk is None:
        product = instance.product
        if product.stock < instance.quantity:
            raise ValidationError(f"Not enough stock for product '{product.name}'. Available: {product.stock}, requested: {instance.quantity}")
        product.stock -= instance.quantity
        product.save()

from django.db import models


class Product(models.Model):
    product_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=255)
    available_stock = models.IntegerField()
    unit_price = models.FloatField()
    tax_percentage = models.FloatField()

    def __str__(self):
        return f"{self.name} ({self.product_id})"


class Customer(models.Model):
    email = models.EmailField(unique=True)

    def __str__(self):
        return self.email


class Purchase(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    total_without_tax = models.FloatField()
    total_tax = models.FloatField()
    net_price = models.FloatField()
    amount_paid = models.FloatField()
    balance_return = models.FloatField()


class PurchaseItem(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)

    quantity = models.IntegerField()
    unit_price = models.FloatField()
    tax_percentage = models.FloatField()

    tax_amount = models.FloatField()
    total_price = models.FloatField()


class Denomination(models.Model):
    value = models.IntegerField(unique=True)

    def __str__(self):
        return str(self.value)


class DenominationBalance(models.Model):
    purchase = models.ForeignKey(Purchase, on_delete=models.CASCADE)
    denomination = models.ForeignKey(Denomination, on_delete=models.CASCADE)
    count = models.IntegerField()
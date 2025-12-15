from django.db import models

class Warehouse(models.Model):
    name=models.CharField()

class Product(models.Model):
    name = models.CharField()
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    place = models.ForeignKey(Warehouse, on_delete=models.CASCADE)

class History(models.Model):
    from_warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='from_warehouses')
    to_warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='to_warehouses')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    date_of_move = models.DateField()

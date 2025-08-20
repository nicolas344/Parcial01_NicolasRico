from django.db import models

# Create your models here.
class Vuelos(models.Model):

    
    Nacional = 'Nacional'
    Internacional = 'Internacional'
    Types = [
        (Nacional, 'Nacional'),
        (Internacional, 'Internacional'),
    ]

    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=Types)
    price = models.DecimalField(max_digits=10, decimal_places=2)
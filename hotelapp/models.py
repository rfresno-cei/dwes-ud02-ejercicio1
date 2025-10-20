from django.db import models

# Create your models here.
class Checkin(models.Model):
    nhotel = models.CharField(max_length=100)
    ncliente = models.CharField(max_length=100)
    dni = models.CharField(max_length=9)
    fechaEntrada = models.DateField()
    fechaSalida = models.DateField()
    precio = models.DecimalField(max_digits=5, decimal_places=2)
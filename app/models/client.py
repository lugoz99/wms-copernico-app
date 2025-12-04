# app/models/Client.py
from django.db import models


class Client(models.Model):
    nombre = models.CharField(max_length=100)
    documento = models.CharField(max_length=50, blank=True)
    telefono = models.CharField(max_length=30, blank=True)
    email = models.EmailField(blank=True)
    direccion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "clientes"

    def __str__(self):
        return self.nombre

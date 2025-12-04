from django.db import models


class Warehouse(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    ubicacion = models.CharField(max_length=200, blank=True)
    capacidad = models.PositiveIntegerField(default=0)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "almacenes"
        ordering = ["nombre"]  # Mantener el orden por nombre

    def __str__(self):
        return self.nombre

from django.db import models


class Category(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(blank=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "categorias"  # Para mantener la tabla igual que en tu DB existente
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

from django.db import models


class Auditory(models.Model):
    """Modelo para registrar información básica de una petición"""

    method = models.CharField(max_length=10)  # GET, POST, etc.
    path = models.CharField(max_length=255)  # URL solicitada
    user_agent = models.CharField(
        max_length=255, null=True, blank=True
    )  # info de cliente
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "Auditory"

    def __str__(self):
        return f"{self.method} {self.path} - {self.created_at}"

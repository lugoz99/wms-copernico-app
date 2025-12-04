from django.db import models
from app.models.user_model import User


class Cliente(models.Model):
    nombre = models.CharField(max_length=255)
    documento = models.CharField(max_length=50, unique=True)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)  # Agregar si existe

    class Meta:
        db_table = "clientes"
        managed = False

    def __str__(self):
        return self.nombre


# app/models/producto.py


class Producto(models.Model):
    codigo = models.CharField(max_length=50)
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField(blank=True, null=True)
    categoria_id = models.IntegerField()
    precio_compra = models.DecimalField(max_digits=10, decimal_places=2)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    stock_minimo = models.IntegerField(default=10)
    stock_actual = models.IntegerField(default=0)
    proveedor_id = models.IntegerField(blank=True, null=True)
    activo = models.BooleanField(default=True)
    created_at = models.DateTimeField(blank=True, null=True)
    updated_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = "productos"
        managed = False

    def __str__(self):
        return self.nombre


class Venta(models.Model):
    ESTADO_CHOICES = [
        ("pendiente", "Pendiente"),
        ("completada", "Completada"),
        ("cancelada", "Cancelada"),
    ]

    TIPO_PAGO_CHOICES = [
        ("efectivo", "Efectivo"),
        ("tarjeta", "Tarjeta"),
        ("transferencia", "Transferencia"),
    ]

    numero_factura = models.CharField(max_length=50, blank=True, null=True)
    cliente = models.ForeignKey(
        Cliente, on_delete=models.PROTECT, related_name="ventas", db_column="cliente_id"
    )
    usuario = models.ForeignKey(
        User, on_delete=models.PROTECT, related_name="ventas", db_column="usuario_id"
    )
    fecha = models.DateField()  # CAMBIO IMPORTANTE: DateTimeField → DateField
    total = models.DecimalField(max_digits=10, decimal_places=2)  # Ajustar decimales
    estado = models.CharField(
        max_length=20, choices=ESTADO_CHOICES, default="pendiente"
    )
    tipo_pago = models.CharField(
        max_length=20, choices=TIPO_PAGO_CHOICES, default="efectivo"
    )
    notas = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)  # Agregar si existe

    class Meta:
        db_table = "ventas"
        managed = False
        ordering = ["-fecha", "-id"]

    def __str__(self):
        return f"{self.numero_factura} - {self.cliente.nombre}"


class DetalleVenta(models.Model):
    venta = models.ForeignKey(
        Venta, on_delete=models.CASCADE, related_name="detalles", db_column="venta_id"
    )
    producto = models.ForeignKey(
        Producto,
        on_delete=models.PROTECT,
        related_name="detalles_venta",
        db_column="producto_id",
    )
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "detalle_ventas"
        managed = False

    def __str__(self):
        return f"{self.producto.nombre} x {self.cantidad}"

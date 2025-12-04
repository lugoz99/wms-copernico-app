from app.models.Auditory import Auditory  # Importar la clase específica
from app.models.sale import Cliente, DetalleVenta, Producto, Venta
from rest_framework import serializers
from app.models.category import Category
from app.models.client import Client

from app.models.warehouse import Warehouse


class AuditorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Auditory
        fields = "__all__"


class RoleSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nombre = serializers.CharField(max_length=100, required=True)
    descripcion = serializers.CharField(
        max_length=255, required=False, allow_blank=True
    )
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "nombre", "descripcion", "activo", "created_at"]


# app/api/serializers.py


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = [
            "id",
            "nombre",
            "documento",
            "telefono",
            "email",
            "direccion",
            "activo",
        ]


class ProductSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    codigo = serializers.CharField(max_length=50, required=True)
    nombre = serializers.CharField(max_length=200, required=True)
    descripcion = serializers.CharField(
        max_length=500, required=False, allow_blank=True
    )
    categoria_id = serializers.IntegerField(required=True)
    precio_compra = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=True
    )
    precio_venta = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=True
    )
    stock_minimo = serializers.IntegerField(required=False, default=10)
    stock_actual = serializers.IntegerField(required=False, default=0)
    activo = serializers.IntegerField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


class SupplierSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nombre = serializers.CharField(max_length=200, required=True)
    ruc = serializers.CharField(max_length=20, required=False, allow_blank=True)
    telefono = serializers.CharField(max_length=20, required=False, allow_blank=True)
    email = serializers.EmailField(required=False, allow_blank=True)
    direccion = serializers.CharField(max_length=255, required=False, allow_blank=True)
    activo = serializers.IntegerField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = ["id", "nombre", "ubicacion", "capacidad", "activo"]


class SaleListSerializer(serializers.Serializer):
    """Serializer para listado de ventas (GET /api/sales/)"""

    id = serializers.IntegerField(read_only=True)
    numero_factura = serializers.CharField(read_only=True)
    fecha = serializers.DateField(read_only=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    estado = serializers.CharField(read_only=True)
    tipo_pago = serializers.CharField(read_only=True)
    cliente_nombre = serializers.CharField(read_only=True)
    cliente_documento = serializers.CharField(read_only=True)
    vendedor = serializers.CharField(read_only=True)
    notas = serializers.CharField(read_only=True, allow_blank=True)


class SaleCreateSerializer(serializers.Serializer):
    """Serializer para crear/editar ventas (POST/PUT /api/sales/)"""

    cliente_id = serializers.IntegerField(required=True)
    usuario_id = serializers.IntegerField(required=True)
    fecha = serializers.DateField(required=True)
    estado = serializers.CharField(required=False, default="completada")
    tipo_pago = serializers.CharField(required=False, default="efectivo")
    notas = serializers.CharField(required=False, allow_blank=True)
    details = serializers.ListField(child=serializers.DictField(), required=True)


class DetalleVentaSerializer(serializers.Serializer):
    producto_id = serializers.IntegerField(required=True)
    cantidad = serializers.IntegerField(required=True, min_value=1)
    precio_unitario = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=True
    )
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, required=True)


class SaleListSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source="cliente.nombre", read_only=True)
    cliente_documento = serializers.CharField(
        source="cliente.documento", read_only=True
    )
    vendedor = serializers.CharField(source="usuario.username", read_only=True)

    class Meta:
        model = Venta
        fields = [
            "id",
            "numero_factura",
            "fecha",
            "total",
            "estado",
            "tipo_pago",
            "cliente_nombre",
            "cliente_documento",
            "vendedor",
            "notas",
        ]


class SaleCreateSerializer(serializers.Serializer):
    cliente_id = serializers.IntegerField(required=True)
    usuario_id = serializers.IntegerField(required=True)
    fecha = serializers.DateField(required=True)
    estado = serializers.CharField(required=False, default="completada")
    tipo_pago = serializers.CharField(required=False, default="efectivo")
    notas = serializers.CharField(required=False, allow_blank=True)
    details = DetalleVentaSerializer(many=True, required=True)

    def validate_cliente_id(self, value):
        try:
            cliente = Cliente.objects.get(id=value)
        except Cliente.DoesNotExist:
            raise serializers.ValidationError("Cliente no existe")
        return value

    def validate_usuario_id(self, value):
        try:
            usuario = User.objects.get(id=value)
        except User.DoesNotExist:
            raise serializers.ValidationError("Usuario no existe")
        return value


# app/api/serializers.py (agregar)
class SaleDetailListSerializer(serializers.Serializer):
    """Serializer para listado de detalles de ventas"""

    id = serializers.IntegerField(read_only=True)
    venta_id = serializers.IntegerField(read_only=True)
    producto_id = serializers.IntegerField(read_only=True)
    producto_nombre = serializers.CharField(read_only=True)
    numero_factura = serializers.CharField(read_only=True)
    cliente_nombre = serializers.CharField(read_only=True)
    cliente_documento = serializers.CharField(read_only=True)
    fecha_venta = serializers.DateField(read_only=True)
    cantidad = serializers.IntegerField(read_only=True)
    precio_unitario = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    venta_total = serializers.DecimalField(
        max_digits=10, decimal_places=2, read_only=True
    )
    venta_estado = serializers.CharField(read_only=True)
    tipo_pago = serializers.CharField(read_only=True)
    vendedor = serializers.CharField(read_only=True)


class SaleDetailCreateSerializer(serializers.Serializer):
    """Serializer para crear/editar detalles de ventas"""

    venta_id = serializers.IntegerField(required=True)
    producto_id = serializers.IntegerField(required=True)
    cantidad = serializers.IntegerField(required=True, min_value=1)
    precio_unitario = serializers.DecimalField(
        max_digits=10, decimal_places=2, required=True, min_value=0
    )
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)


class PurchaseSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    numero_factura = serializers.CharField(
        max_length=50, required=False, allow_blank=True
    )
    proveedor_id = serializers.IntegerField(required=True)
    usuario_id = serializers.IntegerField(required=True)
    fecha = serializers.DateField(required=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    estado = serializers.CharField(max_length=20, required=False, default="pendiente")
    notas = serializers.CharField(required=False, allow_blank=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


class InventoryMovementSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    producto_id = serializers.IntegerField(required=True)
    almacen_id = serializers.IntegerField(required=True)
    tipo_movimiento = serializers.ChoiceField(
        choices=["entrada", "salida", "ajuste"], required=True
    )
    cantidad = serializers.IntegerField(required=True)
    usuario_id = serializers.IntegerField(required=True)
    referencia = serializers.CharField(max_length=100, required=False, allow_blank=True)
    motivo = serializers.CharField(max_length=255, required=False, allow_blank=True)
    fecha = serializers.DateTimeField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)


# ****************************************************************************************************
# app/api/serializers/purchase_detail_serializer.py
class PurchaseDetailSerializer(serializers.Serializer):
    compra_id = serializers.IntegerField(required=True)
    producto_id = serializers.IntegerField(required=True)
    cantidad = serializers.IntegerField(min_value=1)
    precio_unitario = serializers.DecimalField(
        max_digits=10, decimal_places=2, min_value=0
    )


# app/api/serializers.py
from app.models.user_model import User as UserModel


class UserSerializer(serializers.ModelSerializer):
    rol = serializers.CharField(
        source="rol.nombre", read_only=True
    )  # Para mostrar el nombre del rol

    class Meta:
        model = UserModel
        fields = ["id", "username", "email", "nombre_completo", "rol", "activo"]
        read_only_fields = ["id", "rol"]


from app.models.user_model import User, Role


class RoleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ["id", "nombre", "descripcion", "created_at"]


class UserSerializer(serializers.ModelSerializer):
    rol = RoleSerializer(read_only=True)  # Esto muestra el nombre del rol en la API
    rol_id = serializers.PrimaryKeyRelatedField(
        queryset=Role.objects.all(), source="rol", write_only=True
    )

    class Meta:
        model = User
        fields = [
            "id",
            "username",
            "email",
            "nombre_completo",
            "rol",
            "rol_id",
            "activo",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]


# ******************************************************************************************************
class DetalleVentaListSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source="producto.nombre", read_only=True)
    producto_codigo = serializers.CharField(source="producto.codigo", read_only=True)
    numero_factura = serializers.CharField(
        source="venta.numero_factura", read_only=True
    )
    cliente_nombre = serializers.CharField(
        source="venta.cliente.nombre", read_only=True
    )
    fecha_venta = serializers.DateField(source="venta.fecha", read_only=True)

    class Meta:
        model = DetalleVenta
        fields = [
            "id",
            "venta_id",
            "producto_id",
            "producto_nombre",
            "producto_codigo",
            "numero_factura",
            "cliente_nombre",
            "fecha_venta",
            "cantidad",
            "precio_unitario",
            "subtotal",
        ]


class DetalleVentaCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = DetalleVenta
        fields = ["venta_id", "producto_id", "cantidad", "precio_unitario"]

    def validate(self, data):
        # Validar que la venta existe
        try:
            venta = Venta.objects.get(id=data["venta_id"])
        except Venta.DoesNotExist:
            raise serializers.ValidationError({"venta_id": "La venta no existe"})

        # Validar que el producto existe
        try:
            producto = Product.objects.get(id=data["producto_id"])
        except Producto.DoesNotExist:
            raise serializers.ValidationError({"producto_id": "El producto no existe"})

        # Validar cantidad
        if data["cantidad"] <= 0:
            raise serializers.ValidationError(
                {"cantidad": "La cantidad debe ser mayor a 0"}
            )

        # Validar precio
        if data["precio_unitario"] <= 0:
            raise serializers.ValidationError(
                {"precio_unitario": "El precio debe ser mayor a 0"}
            )

        # Calcular subtotal
        data["subtotal"] = data["cantidad"] * data["precio_unitario"]

        return data

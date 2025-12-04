from app.models.Auditory import Auditory  # Importar la clase específica
from rest_framework import serializers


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


class CategorySerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nombre = serializers.CharField(max_length=100, required=True)
    descripcion = serializers.CharField(
        max_length=255, required=False, allow_blank=True
    )
    activo = serializers.IntegerField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


class ClientSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nombre = serializers.CharField(max_length=200, required=True)
    documento = serializers.CharField(max_length=20, required=False, allow_blank=True)
    telefono = serializers.CharField(max_length=20, required=False, allow_blank=True)
    email = serializers.EmailField(required=False, allow_blank=True)
    direccion = serializers.CharField(max_length=255, required=False, allow_blank=True)
    activo = serializers.IntegerField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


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


class WarehouseSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    nombre = serializers.CharField(max_length=100, required=True)
    ubicacion = serializers.CharField(max_length=255, required=False, allow_blank=True)
    capacidad = serializers.IntegerField(required=False, default=0)
    activo = serializers.IntegerField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


class SaleSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    numero_factura = serializers.CharField(max_length=50, read_only=True)
    cliente_id = serializers.IntegerField(required=True)
    usuario_id = serializers.IntegerField(required=True)
    fecha = serializers.DateField(required=True)
    total = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    estado = serializers.CharField(max_length=20, required=False, default="completada")
    tipo_pago = serializers.CharField(max_length=20, required=False, default="efectivo")
    notas = serializers.CharField(required=False, allow_blank=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)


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


# # app/api/serializers.py
# from app.models.user import User as UserModel  # Asegúrate de que la ruta sea correcta


# class UserSerializer(serializers.ModelSerializer):
#     rol = serializers.CharField(
#         source="rol.nombre", read_only=True
#     )  # Para mostrar el nombre del rol

#     class Meta:
#         model = UserModel
#         fields = ["id", "username", "email", "nombre_completo", "rol", "activo"]
#         read_only_fields = ["id", "rol"]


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

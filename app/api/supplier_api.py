# app/api/supplier_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.supplier import Supplier
from app.api.serializers import SupplierSerializer


class SupplierAPIView(APIView):
    """API REST para CRUD de proveedores"""

    def get(self, request, pk=None):
        """
        GET /api/suppliers/ - Listar todos los proveedores
        GET /api/suppliers/{id}/ - Obtener un proveedor específico
        """
        if pk:
            try:
                supplier = Supplier.get_by_id(pk)
                if not supplier:
                    return Response(
                        {"error": "Supplier not found"},
                        status=status.HTTP_404_NOT_FOUND,
                    )
                serializer = SupplierSerializer(supplier)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                suppliers = Supplier.get_all()
                # Opcional: agregar total count
                total = Supplier.count()
                serializer = SupplierSerializer(suppliers, many=True)
                return Response(
                    {"total": total, "suppliers": serializer.data},
                    status=status.HTTP_200_OK,
                )
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/suppliers/ - Crear un nuevo proveedor
        Body: {
            "nombre": "Proveedor XYZ",
            "ruc": "20123456789",
            "telefono": "555-5678",
            "email": "contacto@xyz.com",
            "direccion": "Av. Principal 456"
        }
        """
        try:
            serializer = SupplierSerializer(data=request.data)

            if serializer.is_valid():
                supplier_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "ruc": serializer.validated_data.get("ruc", ""),
                    "telefono": serializer.validated_data.get("telefono", ""),
                    "email": serializer.validated_data.get("email", ""),
                    "direccion": serializer.validated_data.get("direccion", ""),
                }

                new_supplier = Supplier.create(supplier_data)
                response_serializer = SupplierSerializer(new_supplier)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear proveedor: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/suppliers/{id}/ - Actualizar un proveedor completo"""
        try:
            supplier = Supplier.get_by_id(pk)
            if not supplier:
                return Response(
                    {"error": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = SupplierSerializer(data=request.data)

            if serializer.is_valid():
                supplier_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "ruc": serializer.validated_data.get("ruc", ""),
                    "telefono": serializer.validated_data.get("telefono", ""),
                    "email": serializer.validated_data.get("email", ""),
                    "direccion": serializer.validated_data.get("direccion", ""),
                }

                Supplier.update(pk, supplier_data)
                updated_supplier = Supplier.get_by_id(pk)
                response_serializer = SupplierSerializer(updated_supplier)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar proveedor: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/suppliers/{id}/ - Eliminar un proveedor (soft delete)"""
        try:
            supplier = Supplier.get_by_id(pk)
            if not supplier:
                return Response(
                    {"error": "Supplier not found"}, status=status.HTTP_404_NOT_FOUND
                )

            Supplier.delete(pk)

            return Response(
                {"message": "Supplier deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar proveedor: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


# ****************************************************************************************************************

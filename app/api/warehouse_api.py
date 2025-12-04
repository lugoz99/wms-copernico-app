# app/api/warehouse_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.warehouse import Warehouse
from app.api.serializers import WarehouseSerializer


class WarehouseAPIView(APIView):
    """API REST para CRUD de almacenes"""

    def get(self, request, pk=None):
        """
        GET /api/warehouses/ - Listar todos los almacenes
        GET /api/warehouses/{id}/ - Obtener un almacén específico
        """
        if pk:
            try:
                warehouse = Warehouse.get_by_id(pk)
                if not warehouse:
                    return Response(
                        {"error": "Warehouse not found"},
                        status=status.HTTP_404_NOT_FOUND,
                    )
                serializer = WarehouseSerializer(warehouse)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                warehouses = Warehouse.get_all()
                serializer = WarehouseSerializer(warehouses, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/warehouses/ - Crear un nuevo almacén
        Body: {
            "nombre": "Almacén Central",
            "ubicacion": "Zona Industrial",
            "capacidad": 1000
        }
        """
        try:
            serializer = WarehouseSerializer(data=request.data)

            if serializer.is_valid():
                warehouse_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "ubicacion": serializer.validated_data.get("ubicacion", ""),
                    "capacidad": serializer.validated_data.get("capacidad", 0),
                    "activo": 1,
                }

                new_warehouse = Warehouse.create(warehouse_data)
                response_serializer = WarehouseSerializer(new_warehouse)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear almacén: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/warehouses/{id}/ - Actualizar un almacén completo"""
        try:
            warehouse = Warehouse.get_by_id(pk)
            if not warehouse:
                return Response(
                    {"error": "Warehouse not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = WarehouseSerializer(data=request.data)

            if serializer.is_valid():
                warehouse_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "ubicacion": serializer.validated_data.get("ubicacion", ""),
                    "capacidad": serializer.validated_data.get("capacidad", 0),
                    "activo": 1,
                }

                Warehouse.update(pk, warehouse_data)
                updated_warehouse = Warehouse.get_by_id(pk)
                response_serializer = WarehouseSerializer(updated_warehouse)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar almacén: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/warehouses/{id}/ - Eliminar un almacén (soft delete)"""
        try:
            warehouse = Warehouse.get_by_id(pk)
            if not warehouse:
                return Response(
                    {"error": "Warehouse not found"}, status=status.HTTP_404_NOT_FOUND
                )

            Warehouse.delete(pk)

            return Response(
                {"message": "Warehouse deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar almacén: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

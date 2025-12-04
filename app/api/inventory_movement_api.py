# app/api/inventory_movement_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.inventory_movement import InventoryMovement
from app.api.serializers import InventoryMovementSerializer


class InventoryMovementAPIView(APIView):
    """API REST para CRUD de movimientos de inventario"""

    def get(self, request, pk=None):
        """
        GET /api/inventory-movements/ - Listar todos los movimientos
        GET /api/inventory-movements/{id}/ - Obtener un movimiento específico
        """
        if pk:
            try:
                movement = InventoryMovement.get_by_id(pk)
                if not movement:
                    return Response(
                        {"error": "Inventory movement not found"},
                        status=status.HTTP_404_NOT_FOUND,
                    )
                serializer = InventoryMovementSerializer(movement)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                movements = InventoryMovement.get_all()
                serializer = InventoryMovementSerializer(movements, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/inventory-movements/ - Crear un nuevo movimiento
        Body: {
            "producto_id": 1,
            "almacen_id": 1,
            "tipo_movimiento": "entrada",
            "cantidad": 50,
            "usuario_id": 1,
            "referencia": "COMP-001",
            "motivo": "Compra de mercancía"
        }
        """
        try:
            serializer = InventoryMovementSerializer(data=request.data)

            if serializer.is_valid():
                movement_data = {
                    "producto_id": serializer.validated_data.get("producto_id"),
                    "almacen_id": serializer.validated_data.get("almacen_id"),
                    "tipo_movimiento": serializer.validated_data.get("tipo_movimiento"),
                    "cantidad": serializer.validated_data.get("cantidad"),
                    "usuario_id": serializer.validated_data.get("usuario_id"),
                    "referencia": serializer.validated_data.get("referencia", ""),
                    "motivo": serializer.validated_data.get("motivo", ""),
                }

                new_movement = InventoryMovement.create(movement_data)
                response_serializer = InventoryMovementSerializer(new_movement)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear movimiento: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/inventory-movements/{id}/ - Actualizar un movimiento"""
        try:
            movement = InventoryMovement.get_by_id(pk)
            if not movement:
                return Response(
                    {"error": "Inventory movement not found"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            serializer = InventoryMovementSerializer(data=request.data)

            if serializer.is_valid():
                movement_data = {
                    "producto_id": serializer.validated_data.get("producto_id"),
                    "almacen_id": serializer.validated_data.get("almacen_id"),
                    "tipo_movimiento": serializer.validated_data.get("tipo_movimiento"),
                    "cantidad": serializer.validated_data.get("cantidad"),
                    "referencia": serializer.validated_data.get("referencia", ""),
                    "motivo": serializer.validated_data.get("motivo", ""),
                }

                InventoryMovement.update(pk, movement_data)
                updated_movement = InventoryMovement.get_by_id(pk)
                response_serializer = InventoryMovementSerializer(updated_movement)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar movimiento: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/inventory-movements/{id}/ - Eliminar un movimiento"""
        try:
            movement = InventoryMovement.get_by_id(pk)
            if not movement:
                return Response(
                    {"error": "Inventory movement not found"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            InventoryMovement.delete(pk)

            return Response(
                {"message": "Inventory movement deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar movimiento: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

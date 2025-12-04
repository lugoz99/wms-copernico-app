# app/api/warehouse_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.api.serializers import WarehouseSerializer
from app.models.warehouse import Warehouse  # tu modelo ORM


class WarehouseAPIView(APIView):
    """API para listar, crear, obtener, actualizar y eliminar almacenes"""

    def get(self, request, pk=None):
        if pk:
            # Obtener un solo almacén
            try:
                warehouse = Warehouse.objects.get(pk=pk)
            except Warehouse.DoesNotExist:
                return Response(
                    {"error": "Warehouse not found"},
                    status=status.HTTP_404_NOT_FOUND,
                )
            serializer = WarehouseSerializer(warehouse)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # Listar todos los almacenes
        warehouses = Warehouse.objects.filter(activo=True).order_by("nombre")
        serializer = WarehouseSerializer(warehouses, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = WarehouseSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk=None):
        if not pk:
            return Response(
                {"error": "Warehouse ID required"}, status=status.HTTP_400_BAD_REQUEST
            )
        try:
            warehouse = Warehouse.objects.get(pk=pk)
        except Warehouse.DoesNotExist:
            return Response(
                {"error": "Warehouse not found"}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = WarehouseSerializer(warehouse, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None):
        if not pk:
            return Response(
                {"error": "Warehouse ID required"}, status=status.HTTP_400_BAD_REQUEST
            )
        try:
            warehouse = Warehouse.objects.get(pk=pk)
        except Warehouse.DoesNotExist:
            return Response(
                {"error": "Warehouse not found"}, status=status.HTTP_404_NOT_FOUND
            )

        # Soft delete
        warehouse.activo = False
        warehouse.save()
        return Response({"message": "Warehouse deactivated"}, status=status.HTTP_200_OK)

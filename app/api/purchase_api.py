# app/api/purchase_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.purchase import Purchase
from app.api.serializers import PurchaseSerializer


class PurchaseAPIView(APIView):
    """API REST para CRUD de compras"""

    def get(self, request, pk=None):
        """
        GET /api/purchases/ - Listar todas las compras
        GET /api/purchases/{id}/ - Obtener una compra específica con detalles
        """
        if pk:
            try:
                purchase = Purchase.get_by_id(pk)
                if not purchase:
                    return Response(
                        {"error": "Purchase not found"},
                        status=status.HTTP_404_NOT_FOUND,
                    )

                # Obtener detalles de la compra
                details = Purchase.get_details(pk)

                serializer = PurchaseSerializer(purchase)
                response_data = serializer.data
                response_data["details"] = details

                return Response(response_data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                purchases = Purchase.get_all()
                serializer = PurchaseSerializer(purchases, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/purchases/ - Crear una nueva compra
        Body: {
            "numero_factura": "C-001",
            "proveedor_id": 1,
            "usuario_id": 1,
            "fecha": "2024-12-03",
            "estado": "completada",
            "notas": "Compra de inventario",
            "details": [
                {
                    "producto_id": 1,
                    "cantidad": 10,
                    "precio_unitario": 50.00,
                    "subtotal": 500.00
                }
            ]
        }
        """
        try:
            serializer = PurchaseSerializer(data=request.data)

            if serializer.is_valid():
                details = request.data.get("details", [])

                if not details:
                    return Response(
                        {"error": "Debe agregar al menos un producto"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Calcular total
                total = sum(float(d.get("subtotal", 0)) for d in details)

                purchase_data = {
                    "numero_factura": serializer.validated_data.get(
                        "numero_factura", ""
                    ),
                    "proveedor_id": serializer.validated_data.get("proveedor_id"),
                    "usuario_id": serializer.validated_data.get("usuario_id"),
                    "fecha": serializer.validated_data.get("fecha"),
                    "total": total,
                    "estado": serializer.validated_data.get("estado", "pendiente"),
                    "notas": serializer.validated_data.get("notas", ""),
                }

                new_purchase = Purchase.create(purchase_data, details)
                response_serializer = PurchaseSerializer(new_purchase)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear compra: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/purchases/{id}/ - Actualizar una compra completa"""
        try:
            purchase = Purchase.get_by_id(pk)
            if not purchase:
                return Response(
                    {"error": "Purchase not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = PurchaseSerializer(data=request.data)

            if serializer.is_valid():
                details = request.data.get("details", [])

                # Calcular total
                total = (
                    sum(float(d.get("subtotal", 0)) for d in details)
                    if details
                    else purchase.get("total", 0)
                )

                purchase_data = {
                    "numero_factura": serializer.validated_data.get(
                        "numero_factura", ""
                    ),
                    "proveedor_id": serializer.validated_data.get("proveedor_id"),
                    "fecha": serializer.validated_data.get("fecha"),
                    "total": total,
                    "estado": serializer.validated_data.get("estado", "pendiente"),
                    "notas": serializer.validated_data.get("notas", ""),
                }

                Purchase.update(pk, purchase_data)

                # Actualizar detalles si se proporcionan
                if details:
                    Purchase.update_details(pk, details)

                updated_purchase = Purchase.get_by_id(pk)
                response_serializer = PurchaseSerializer(updated_purchase)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar compra: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/purchases/{id}/ - Eliminar una compra"""
        try:
            purchase = Purchase.get_by_id(pk)
            if not purchase:
                return Response(
                    {"error": "Purchase not found"}, status=status.HTTP_404_NOT_FOUND
                )

            Purchase.delete(pk)

            return Response(
                {"message": "Purchase deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar compra: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

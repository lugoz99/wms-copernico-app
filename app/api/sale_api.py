# app/api/sale_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.sale import Sale
from app.api.serializers import SaleSerializer
from datetime import date


class SaleAPIView(APIView):
    """API REST para CRUD de ventas"""

    def get(self, request, pk=None):
        """
        GET /api/sales/ - Listar todas las ventas
        GET /api/sales/{id}/ - Obtener una venta específica con detalles
        """
        if pk:
            try:
                sale = Sale.get_by_id(pk)
                if not sale:
                    return Response(
                        {"error": "Sale not found"}, status=status.HTTP_404_NOT_FOUND
                    )

                # Obtener detalles de la venta
                details = Sale.get_details(pk)

                serializer = SaleSerializer(sale)
                response_data = serializer.data
                response_data["details"] = details

                return Response(response_data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                sales = Sale.get_all()
                serializer = SaleSerializer(sales, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/sales/ - Crear una nueva venta
        Body: {
            "cliente_id": 1,
            "usuario_id": 1,
            "fecha": "2024-12-03",
            "estado": "completada",
            "tipo_pago": "efectivo",
            "notas": "Venta al contado",
            "details": [
                {
                    "producto_id": 1,
                    "cantidad": 2,
                    "precio_unitario": 100.00,
                    "subtotal": 200.00
                }
            ]
        }
        """
        try:
            serializer = SaleSerializer(data=request.data)

            if serializer.is_valid():
                details = request.data.get("details", [])

                if not details:
                    return Response(
                        {"error": "Debe agregar al menos un producto"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Calcular total
                total = sum(float(d.get("subtotal", 0)) for d in details)

                # Generar número de factura
                from datetime import datetime

                numero_factura = f"F-{datetime.now().strftime('%Y%m%d%H%M%S')}"

                sale_data = {
                    "numero_factura": numero_factura,
                    "cliente_id": serializer.validated_data.get("cliente_id"),
                    "usuario_id": serializer.validated_data.get("usuario_id"),
                    "fecha": serializer.validated_data.get("fecha", str(date.today())),
                    "total": total,
                    "estado": serializer.validated_data.get("estado", "completada"),
                    "tipo_pago": serializer.validated_data.get("tipo_pago", "efectivo"),
                    "notas": serializer.validated_data.get("notas", ""),
                }

                new_sale = Sale.create(sale_data, details)
                response_serializer = SaleSerializer(new_sale)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear venta: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/sales/{id}/ - Actualizar una venta completa"""
        try:
            sale = Sale.get_by_id(pk)
            if not sale:
                return Response(
                    {"error": "Sale not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = SaleSerializer(data=request.data)

            if serializer.is_valid():
                details = request.data.get("details", [])

                if not details:
                    return Response(
                        {"error": "Debe agregar al menos un producto"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Calcular total
                total = sum(float(d.get("subtotal", 0)) for d in details)

                sale_data = {
                    "numero_factura": request.data.get(
                        "numero_factura", sale.get("numero_factura")
                    ),
                    "cliente_id": serializer.validated_data.get("cliente_id"),
                    "fecha": serializer.validated_data.get("fecha"),
                    "total": total,
                    "estado": serializer.validated_data.get("estado", "completada"),
                    "tipo_pago": serializer.validated_data.get("tipo_pago", "efectivo"),
                    "notas": serializer.validated_data.get("notas", ""),
                }

                Sale.update(pk, sale_data, details)
                updated_sale = Sale.get_by_id(pk)
                response_serializer = SaleSerializer(updated_sale)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar venta: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/sales/{id}/ - Eliminar una venta"""
        try:
            sale = Sale.get_by_id(pk)
            if not sale:
                return Response(
                    {"error": "Sale not found"}, status=status.HTTP_404_NOT_FOUND
                )

            Sale.delete(pk)

            return Response(
                {"message": "Sale deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar venta: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

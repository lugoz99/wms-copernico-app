# app/api/sale_detail_api.py - SOLUCIÓN INMEDIATA
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from django.db import models
from rest_framework.pagination import PageNumberPagination

from app.models.sale import DetalleVenta, Venta
from app.api.serializers import DetalleVentaListSerializer, DetalleVentaCreateSerializer


class SaleDetailAPIView(APIView):
    """API REST para CRUD de detalles de ventas usando Django ORM"""

    class SaleDetailPagination(PageNumberPagination):
        page_size = 20
        page_size_query_param = "page_size"
        max_page_size = 100

    def get(self, request, pk=None):
        if pk:
            try:
                # OPCIÓN A: Consulta SIN select_related para producto
                detalle = DetalleVenta.objects.select_related(
                    "venta", "venta__cliente"  # Solo estas relaciones
                ).get(id=pk)

                # Cargar producto por separado si lo necesitas
                # detalle.producto  # Esto se cargará lazy

                serializer = DetalleVentaListSerializer(detalle)
                return Response(serializer.data, status=status.HTTP_200_OK)

            except DetalleVenta.DoesNotExist:
                return Response(
                    {"error": "Detalle de venta no encontrado"},
                    status=status.HTTP_404_NOT_FOUND,
                )
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                # OPCIÓN B: Solo relacionar venta y cliente
                detalles = (
                    DetalleVenta.objects.select_related("venta", "venta__cliente")
                    .all()
                    .order_by("-venta__fecha", "-id")
                )

                paginator = self.SaleDetailPagination()
                page = paginator.paginate_queryset(detalles, request)

                if page is not None:
                    serializer = DetalleVentaListSerializer(page, many=True)
                    return paginator.get_paginated_response(serializer.data)

                serializer = DetalleVentaListSerializer(detalles, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)

            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    @transaction.atomic
    def post(self, request):
        try:
            serializer = DetalleVentaCreateSerializer(data=request.data)

            if serializer.is_valid():
                detalle = serializer.save()
                self._actualizar_total_venta(detalle.venta_id)

                # Obtener sin select_related problemático
                detalle_creado = DetalleVenta.objects.select_related(
                    "venta", "venta__cliente"
                ).get(id=detalle.id)

                response_serializer = DetalleVentaListSerializer(detalle_creado)
                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear detalle: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    # ... (put y delete igual, solo cambia las consultas select_related)

    def _actualizar_total_venta(self, venta_id):
        """Actualizar el total de una venta basado en sus detalles"""
        try:
            venta = Venta.objects.get(id=venta_id)
            nuevo_total = (
                DetalleVenta.objects.filter(venta_id=venta_id).aggregate(
                    total=models.Sum("subtotal")
                )["total"]
                or 0
            )
            venta.total = nuevo_total
            venta.save()

        except Exception as e:
            raise Exception(f"Error al actualizar total de venta: {str(e)}")


class SaleDetailBySaleAPIView(APIView):
    """API para obtener detalles de una venta específica"""

    def get(self, request, sale_id=None):
        try:
            if not sale_id:
                return Response(
                    {"error": "ID de venta requerido"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            Venta.objects.get(id=sale_id)

            # Solo relacionar venta, no producto
            detalles = DetalleVenta.objects.select_related(
                "venta"  # Solo venta
            ).filter(venta_id=sale_id)

            serializer = DetalleVentaListSerializer(detalles, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

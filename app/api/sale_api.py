from app.models.sale import DetalleVenta, Venta
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from datetime import datetime, date
from rest_framework.pagination import PageNumberPagination

from app.api.serializers import SaleListSerializer, SaleCreateSerializer


class SaleAPIView(APIView):
    """API REST para CRUD de ventas usando Django ORM"""

    class SalePagination(PageNumberPagination):
        page_size = 10
        page_size_query_param = "page_size"
        max_page_size = 100

    def get(self, request, pk=None):
        if pk:
            try:
                venta = Venta.objects.select_related("cliente", "usuario").get(id=pk)
                detalles = venta.detalles.all().select_related("producto")

                serializer = SaleListSerializer(venta)
                response_data = serializer.data
                response_data["details"] = [
                    {
                        "id": det.id,
                        "producto_id": det.producto.id,
                        "cantidad": det.cantidad,
                        "precio_unitario": float(det.precio_unitario),
                        "subtotal": float(det.subtotal),
                        "producto_nombre": det.producto.nombre,
                        "producto_codigo": det.producto.codigo,
                    }
                    for det in detalles
                ]

                return Response(response_data, status=status.HTTP_200_OK)

            except Venta.DoesNotExist:
                return Response(
                    {"error": "Venta no encontrada"}, status=status.HTTP_404_NOT_FOUND
                )
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                # Obtener todas las ventas con relaciones
                ventas = Venta.objects.select_related("cliente", "usuario").all()

                # Aplicar paginación
                paginator = self.SalePagination()
                page = paginator.paginate_queryset(ventas, request)

                if page is not None:
                    serializer = SaleListSerializer(page, many=True)
                    return paginator.get_paginated_response(serializer.data)

                serializer = SaleListSerializer(ventas, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)

            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    @transaction.atomic
    def post(self, request):
        try:
            serializer = SaleCreateSerializer(data=request.data)

            if serializer.is_valid():
                details = serializer.validated_data.get("details", [])

                if not details:
                    return Response(
                        {"error": "Debe agregar al menos un producto"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Calcular total
                total = sum(float(d["subtotal"]) for d in details)

                # Generar número de factura
                numero_factura = f"F-{datetime.now().strftime('%Y%m%d%H%M%S')}"

                # Obtener fecha del serializer - FIX para el error
                fecha_date = serializer.validated_data.get("fecha", date.today())

                # Convertir date a datetime para el modelo DateTimeField
                # Usamos combine para crear un datetime a partir de date
                # Añadimos la hora actual o medianoche
                fecha_datetime = datetime.combine(fecha_date, datetime.min.time())

                # Crear venta
                venta = Venta(
                    numero_factura=numero_factura,
                    cliente_id=serializer.validated_data["cliente_id"],
                    usuario_id=serializer.validated_data["usuario_id"],
                    fecha=fecha_datetime,  # Ahora es datetime, no date
                    total=total,
                    estado=serializer.validated_data.get("estado", "completada"),
                    tipo_pago=serializer.validated_data.get("tipo_pago", "efectivo"),
                    notas=serializer.validated_data.get("notas", ""),
                )
                venta.save()

                # Crear detalles de venta
                detalles_a_crear = []
                for detail in details:
                    detalle = DetalleVenta(
                        venta=venta,
                        producto_id=detail["producto_id"],
                        cantidad=detail["cantidad"],
                        precio_unitario=detail["precio_unitario"],
                        subtotal=detail["subtotal"],
                    )
                    detalles_a_crear.append(detalle)

                DetalleVenta.objects.bulk_create(detalles_a_crear)

                # Obtener la venta creada con relaciones
                venta_creada = Venta.objects.select_related("cliente", "usuario").get(
                    id=venta.id
                )
                response_serializer = SaleListSerializer(venta_creada)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            import traceback

            error_details = traceback.format_exc()
            return Response(
                {"error": f"Error al crear venta: {str(e)}", "trace": error_details},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @transaction.atomic
    def put(self, request, pk=None):
        try:
            if not pk:
                return Response(
                    {"error": "ID de venta requerido"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Verificar si la venta existe
            try:
                venta = Venta.objects.get(id=pk)
            except Venta.DoesNotExist:
                return Response(
                    {"error": "Venta no encontrada"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = SaleCreateSerializer(data=request.data)

            if serializer.is_valid():
                details = serializer.validated_data.get("details", [])

                if not details:
                    return Response(
                        {"error": "Debe agregar al menos un producto"},
                        status=status.HTTP_400_BAD_REQUEST,
                    )

                # Calcular total
                total = sum(float(d["subtotal"]) for d in details)

                # Convertir fecha date a datetime - FIX
                fecha_date = serializer.validated_data["fecha"]
                fecha_datetime = datetime.combine(fecha_date, datetime.min.time())

                # Actualizar venta
                venta.numero_factura = request.data.get(
                    "numero_factura", venta.numero_factura
                )
                venta.cliente_id = serializer.validated_data["cliente_id"]
                venta.fecha = fecha_datetime  # Usar datetime
                venta.total = total
                venta.estado = serializer.validated_data.get("estado", "completada")
                venta.tipo_pago = serializer.validated_data.get("tipo_pago", "efectivo")
                venta.notas = serializer.validated_data.get("notas", "")
                venta.save()

                # Eliminar detalles anteriores
                venta.detalles.all().delete()

                # Crear nuevos detalles
                detalles_a_crear = []
                for detail in details:
                    detalle = DetalleVenta(
                        venta=venta,
                        producto_id=detail["producto_id"],
                        cantidad=detail["cantidad"],
                        precio_unitario=detail["precio_unitario"],
                        subtotal=detail["subtotal"],
                    )
                    detalles_a_crear.append(detalle)

                DetalleVenta.objects.bulk_create(detalles_a_crear)

                # Obtener venta actualizada
                venta_actualizada = Venta.objects.select_related(
                    "cliente", "usuario"
                ).get(id=pk)
                response_serializer = SaleListSerializer(venta_actualizada)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            import traceback

            error_details = traceback.format_exc()
            return Response(
                {
                    "error": f"Error al actualizar venta: {str(e)}",
                    "trace": error_details,
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    @transaction.atomic
    def delete(self, request, pk=None):
        try:
            if not pk:
                return Response(
                    {"error": "ID de venta requerido"},
                    status=status.HTTP_400_BAD_REQUEST,
                )

            # Verificar si la venta existe
            try:
                venta = Venta.objects.get(id=pk)
            except Venta.DoesNotExist:
                return Response(
                    {"error": "Venta no encontrada"}, status=status.HTTP_404_NOT_FOUND
                )

            # Eliminar la venta (los detalles se eliminarán en cascada)
            venta.delete()

            return Response(
                {"message": "Venta eliminada correctamente"}, status=status.HTTP_200_OK
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar venta: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )


class SaleStatsAPIView(APIView):
    """API para estadísticas de ventas usando Django ORM"""

    def get(self, request):
        try:
            # Contar total de ventas
            total_ventas = Venta.objects.count()

            # Total de ventas del mes actual
            hoy = timezone.now()
            total_mes = (
                Venta.objects.filter(
                    fecha__month=hoy.month, fecha__year=hoy.year, estado="completada"
                ).aggregate(total=Sum("total"))["total"]
                or 0
            )

            # Obtener ventas recientes (últimas 5)
            ventas_recientes = Venta.objects.select_related("cliente").order_by(
                "-fecha"
            )[:5]

            return Response(
                {
                    "total_ventas": total_ventas,
                    "total_ventas_mes": float(total_mes),
                    "ventas_recientes": SaleListSerializer(
                        ventas_recientes, many=True
                    ).data,
                },
                status=status.HTTP_200_OK,
            )

        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

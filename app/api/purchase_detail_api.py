# app/api/purchase_detail_api.py
from config.database import Database
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class PurchaseDetailAPIView(APIView):
    """API REST para CRUD de detalle de compras usando queries nativas"""

    def get(self, request, detail_id=None):
        try:
            if detail_id:
                query = """
                    SELECT dc.*, 
                           p.nombre as producto_nombre,
                           p.precio as producto_precio,
                           c.numero_factura,
                           c.fecha as fecha_compra,
                           c.total as compra_total,
                           c.estado as compra_estado,
                           pr.nombre as proveedor_nombre
                    FROM detalle_compras dc
                    INNER JOIN productos p ON dc.producto_id = p.id
                    INNER JOIN compras c ON dc.compra_id = c.id
                    INNER JOIN proveedores pr ON c.proveedor_id = pr.id
                    WHERE dc.id = %s
                """
                result = Database.execute_query(query, (detail_id,))
                if not result:
                    return Response(
                        {"error": "Detalle no encontrado"},
                        status=status.HTTP_404_NOT_FOUND,
                    )
                return Response(result[0])
            else:
                query = """
                    SELECT dc.*, 
                           p.nombre as producto_nombre,
                           c.numero_factura,
                           c.fecha as fecha_compra,
                           pr.nombre as proveedor_nombre
                    FROM detalle_compras dc
                    INNER JOIN productos p ON dc.producto_id = p.id
                    INNER JOIN compras c ON dc.compra_id = c.id
                    INNER JOIN proveedores pr ON c.proveedor_id = pr.id
                    ORDER BY c.fecha DESC, dc.id DESC
                """
                details = Database.execute_query(query)
                return Response(details)
        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    def post(self, request):
        serializer = PurchaseDetailSerializer(data=request.data)
        if serializer.is_valid():
            try:
                compra_id = serializer.validated_data["compra_id"]
                producto_id = serializer.validated_data["producto_id"]
                cantidad = serializer.validated_data["cantidad"]
                precio_unitario = serializer.validated_data["precio_unitario"]
                subtotal = cantidad * float(precio_unitario)

                insert_query = """
                    INSERT INTO detalle_compras (compra_id, producto_id, cantidad, precio_unitario, subtotal)
                    VALUES (%s, %s, %s, %s, %s)
                """
                Database.execute_query(
                    insert_query,
                    (compra_id, producto_id, cantidad, precio_unitario, subtotal),
                    fetch=False,
                )

                # Actualizar total
                update_query = """
                    UPDATE compras
                    SET total = (SELECT SUM(subtotal) FROM detalle_compras WHERE compra_id = %s)
                    WHERE id = %s
                """
                Database.execute_query(
                    update_query, (compra_id, compra_id), fetch=False
                )

                return Response(
                    {"message": "Detalle creado correctamente"},
                    status=status.HTTP_201_CREATED,
                )
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, detail_id):
        serializer = PurchaseDetailSerializer(data=request.data)
        if serializer.is_valid():
            try:
                query = "SELECT compra_id FROM detalle_compras WHERE id = %s"
                result = Database.execute_query(query, (detail_id,))
                if not result:
                    return Response(
                        {"error": "Detalle no encontrado"},
                        status=status.HTTP_404_NOT_FOUND,
                    )

                compra_id = result[0]["compra_id"]
                cantidad = serializer.validated_data["cantidad"]
                precio_unitario = serializer.validated_data["precio_unitario"]
                subtotal = cantidad * float(precio_unitario)

                update_query = """
                    UPDATE detalle_compras
                    SET cantidad=%s, precio_unitario=%s, subtotal=%s
                    WHERE id=%s
                """
                Database.execute_query(
                    update_query,
                    (cantidad, precio_unitario, subtotal, detail_id),
                    fetch=False,
                )

                # Actualizar total
                update_total_query = """
                    UPDATE compras
                    SET total = (SELECT SUM(subtotal) FROM detalle_compras WHERE compra_id = %s)
                    WHERE id = %s
                """
                Database.execute_query(
                    update_total_query, (compra_id, compra_id), fetch=False
                )

                return Response({"message": "Detalle actualizado correctamente"})
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, detail_id):
        try:
            query = "SELECT compra_id FROM detalle_compras WHERE id = %s"
            result = Database.execute_query(query, (detail_id,))
            if not result:
                return Response(
                    {"error": "Detalle no encontrado"}, status=status.HTTP_404_NOT_FOUND
                )

            compra_id = result[0]["compra_id"]

            delete_query = "DELETE FROM detalle_compras WHERE id = %s"
            Database.execute_query(delete_query, (detail_id,), fetch=False)

            update_query = """
                UPDATE compras
                SET total = COALESCE((SELECT SUM(subtotal) FROM detalle_compras WHERE compra_id = %s), 0)
                WHERE id = %s
            """
            Database.execute_query(update_query, (compra_id, compra_id), fetch=False)

            return Response(
                {"message": "Detalle eliminado correctamente"},
                status=status.HTTP_204_NO_CONTENT,
            )
        except Exception as e:
            return Response(
                {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

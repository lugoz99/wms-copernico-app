# app/api/product_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.product import Product
from app.api.serializers import ProductSerializer


class ProductAPIView(APIView):
    """API REST para CRUD de productos"""

    def get(self, request, pk=None):
        """
        GET /api/products/ - Listar todos los productos
        GET /api/products/{id}/ - Obtener un producto específico
        """
        if pk:
            try:
                product = Product.get_by_id(pk)
                if not product:
                    return Response(
                        {"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND
                    )
                serializer = ProductSerializer(product)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                products = Product.get_all()
                serializer = ProductSerializer(products, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/products/ - Crear un nuevo producto
        Body: {
            "codigo": "PROD001",
            "nombre": "Laptop HP",
            "descripcion": "Laptop HP 15 pulgadas",
            "categoria_id": 1,
            "precio_compra": 500.00,
            "precio_venta": 750.00,
            "stock_minimo": 10,
            "stock_actual": 50
        }
        """
        try:
            serializer = ProductSerializer(data=request.data)

            if serializer.is_valid():
                product_data = {
                    "codigo": serializer.validated_data.get("codigo"),
                    "nombre": serializer.validated_data.get("nombre"),
                    "descripcion": serializer.validated_data.get("descripcion", ""),
                    "categoria_id": serializer.validated_data.get("categoria_id"),
                    "precio_compra": serializer.validated_data.get("precio_compra"),
                    "precio_venta": serializer.validated_data.get("precio_venta"),
                    "stock_minimo": serializer.validated_data.get("stock_minimo", 10),
                    "stock_actual": serializer.validated_data.get("stock_actual", 0),
                    "activo": 1,
                }

                new_product = Product.create(product_data)
                response_serializer = ProductSerializer(new_product)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear producto: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/products/{id}/ - Actualizar un producto completo"""
        try:
            product = Product.get_by_id(pk)
            if not product:
                return Response(
                    {"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = ProductSerializer(data=request.data)

            if serializer.is_valid():
                product_data = {
                    "codigo": serializer.validated_data.get("codigo"),
                    "nombre": serializer.validated_data.get("nombre"),
                    "descripcion": serializer.validated_data.get("descripcion", ""),
                    "categoria_id": serializer.validated_data.get("categoria_id"),
                    "precio_compra": serializer.validated_data.get("precio_compra"),
                    "precio_venta": serializer.validated_data.get("precio_venta"),
                    "stock_minimo": serializer.validated_data.get("stock_minimo", 10),
                    "stock_actual": serializer.validated_data.get("stock_actual", 0),
                    "activo": 1,
                }

                Product.update(pk, product_data)
                updated_product = Product.get_by_id(pk)
                response_serializer = ProductSerializer(updated_product)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar producto: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/products/{id}/ - Eliminar un producto (soft delete)"""
        try:
            product = Product.get_by_id(pk)
            if not product:
                return Response(
                    {"error": "Product not found"}, status=status.HTTP_404_NOT_FOUND
                )

            Product.delete(pk)

            return Response(
                {"message": "Product deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar producto: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

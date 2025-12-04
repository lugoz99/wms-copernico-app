# app/api/category_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.category import Category
from app.api.serializers import CategorySerializer


class CategoryAPIView(APIView):
    """API REST para CRUD de categorías"""

    def get(self, request, pk=None):
        """
        GET /api/categories/ - Listar todas las categorías
        GET /api/categories/{id}/ - Obtener una categoría específica
        """
        if pk:
            try:
                category = Category.get_by_id(pk)
                if not category:
                    return Response(
                        {"error": "Category not found"},
                        status=status.HTTP_404_NOT_FOUND,
                    )
                serializer = CategorySerializer(category)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                categories = Category.get_all()
                serializer = CategorySerializer(categories, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/categories/ - Crear una nueva categoría
        Body: {"nombre": "Electrónica", "descripcion": "Productos electrónicos"}
        """
        try:
            serializer = CategorySerializer(data=request.data)

            if serializer.is_valid():
                category_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "descripcion": serializer.validated_data.get("descripcion", ""),
                    "activo": 1,
                }

                new_category = Category.create(category_data)
                response_serializer = CategorySerializer(new_category)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear categoría: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/categories/{id}/ - Actualizar una categoría completa"""
        try:
            category = Category.get_by_id(pk)
            if not category:
                return Response(
                    {"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = CategorySerializer(data=request.data)

            if serializer.is_valid():
                category_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "descripcion": serializer.validated_data.get("descripcion", ""),
                    "activo": 1,
                }

                Category.update(pk, category_data)
                updated_category = Category.get_by_id(pk)
                response_serializer = CategorySerializer(updated_category)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar categoría: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/categories/{id}/ - Eliminar una categoría (soft delete)"""
        try:
            category = Category.get_by_id(pk)
            if not category:
                return Response(
                    {"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND
                )

            Category.delete(pk)

            return Response(
                {"message": "Category deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar categoría: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

# app/api/category_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.category import Category
from app.api.serializers import CategorySerializer


class CategoryAPIView(APIView):
    """API para listar, obtener, crear, actualizar y eliminar categorías"""

    def get(self, request, pk=None):
        if pk:
            try:
                category = Category.objects.get(pk=pk, activo=True)
            except Category.DoesNotExist:
                return Response(
                    {"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND
                )
            serializer = CategorySerializer(category)
            return Response(serializer.data)
        else:
            categories = Category.objects.filter(activo=True).order_by("nombre")
            serializer = CategorySerializer(categories, many=True)
            return Response(serializer.data)

    def post(self, request):
        serializer = CategorySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk=None):
        if not pk:
            return Response(
                {"error": "ID is required for update"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            category = Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            return Response(
                {"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = CategorySerializer(category, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None):
        if not pk:
            return Response(
                {"error": "ID is required for delete"},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            category = Category.objects.get(pk=pk)
        except Category.DoesNotExist:
            return Response(
                {"error": "Category not found"}, status=status.HTTP_404_NOT_FOUND
            )
        category.activo = False  # Soft delete
        category.save()
        return Response({"message": "Category deleted"}, status=status.HTTP_200_OK)

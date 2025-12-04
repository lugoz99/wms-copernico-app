# app/api/client_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from app.api.serializers import ClientSerializer
from app.models.client import Client


class ClientAPIView(APIView):
    """API de Clientes con paginación"""

    class ClientPagination(PageNumberPagination):
        page_size = 5  # por defecto 5 por página
        page_size_query_param = "page_size"
        max_page_size = 50

    def get(self, request, pk=None):
        if pk:
            # Obtener cliente específico
            try:
                client = Client.objects.get(pk=pk, activo=True)
            except Client.DoesNotExist:
                return Response(
                    {"error": "Client not found"}, status=status.HTTP_404_NOT_FOUND
                )
            serializer = ClientSerializer(client)
            return Response(serializer.data, status=status.HTTP_200_OK)

        # Listar todos los clientes activos con paginación
        clients = Client.objects.filter(activo=True).order_by("id")
        paginator = self.ClientPagination()
        result_page = paginator.paginate_queryset(clients, request)
        serializer = ClientSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)

    def post(self, request):
        serializer = ClientSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk=None):
        if not pk:
            return Response(
                {"error": "Client ID required"}, status=status.HTTP_400_BAD_REQUEST
            )
        try:
            client = Client.objects.get(pk=pk, activo=True)
        except Client.DoesNotExist:
            return Response(
                {"error": "Client not found"}, status=status.HTTP_404_NOT_FOUND
            )

        serializer = ClientSerializer(client, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk=None):
        if not pk:
            return Response(
                {"error": "Client ID required"}, status=status.HTTP_400_BAD_REQUEST
            )
        try:
            client = Client.objects.get(pk=pk, activo=True)
        except Client.DoesNotExist:
            return Response(
                {"error": "Client not found"}, status=status.HTTP_404_NOT_FOUND
            )

        # Soft delete
        client.activo = False
        client.save()
        return Response({"message": "Client deactivated"}, status=status.HTTP_200_OK)

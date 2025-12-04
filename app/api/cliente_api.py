# app/api/client_api.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.client import Client
from app.api.serializers import ClientSerializer


class ClientAPIView(APIView):
    """API REST para CRUD de clientes"""

    def get(self, request, pk=None):
        """
        GET /api/clients/ - Listar todos los clientes
        GET /api/clients/{id}/ - Obtener un cliente específico
        """
        if pk:
            try:
                client = Client.get_by_id(pk)
                if not client:
                    return Response(
                        {"error": "Client not found"}, status=status.HTTP_404_NOT_FOUND
                    )
                serializer = ClientSerializer(client)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            try:
                clients = Client.get_all()
                serializer = ClientSerializer(clients, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/clients/ - Crear un nuevo cliente
        Body: {
            "nombre": "Juan Pérez",
            "documento": "12345678",
            "telefono": "555-1234",
            "email": "juan@example.com",
            "direccion": "Calle 123"
        }
        """
        try:
            serializer = ClientSerializer(data=request.data)

            if serializer.is_valid():
                client_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "documento": serializer.validated_data.get("documento", ""),
                    "telefono": serializer.validated_data.get("telefono", ""),
                    "email": serializer.validated_data.get("email", ""),
                    "direccion": serializer.validated_data.get("direccion", ""),
                    "activo": 1,
                }

                new_client = Client.create(client_data)
                response_serializer = ClientSerializer(new_client)

                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear cliente: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """PUT /api/clients/{id}/ - Actualizar un cliente completo"""
        try:
            client = Client.get_by_id(pk)
            if not client:
                return Response(
                    {"error": "Client not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = ClientSerializer(data=request.data)

            if serializer.is_valid():
                client_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "documento": serializer.validated_data.get("documento", ""),
                    "telefono": serializer.validated_data.get("telefono", ""),
                    "email": serializer.validated_data.get("email", ""),
                    "direccion": serializer.validated_data.get("direccion", ""),
                    "activo": 1,
                }

                Client.update(pk, client_data)
                updated_client = Client.get_by_id(pk)
                response_serializer = ClientSerializer(updated_client)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar cliente: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """DELETE /api/clients/{id}/ - Eliminar un cliente (soft delete)"""
        try:
            client = Client.get_by_id(pk)
            if not client:
                return Response(
                    {"error": "Client not found"}, status=status.HTTP_404_NOT_FOUND
                )

            Client.delete(pk)

            return Response(
                {"message": "Client deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar cliente: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

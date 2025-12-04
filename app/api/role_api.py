from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.models.role import Role
from app.api.serializers import RoleSerializer  # Necesitarás crear este serializer


class RoleAPIView(APIView):
    """API REST para CRUD de roles"""

    def get(self, request, pk=None):
        """
        GET /api/roles/ - Listar todos los roles
        GET /api/roles/{id}/ - Obtener un rol específico
        """
        if pk:
            # Obtener un rol específico
            try:
                role = Role.get_by_id(pk)
                if not role:
                    return Response(
                        {"error": "Role not found"}, status=status.HTTP_404_NOT_FOUND
                    )
                serializer = RoleSerializer(role)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        else:
            # Listar todos los roles
            try:
                roles = Role.get_all()
                serializer = RoleSerializer(roles, many=True)
                return Response(serializer.data, status=status.HTTP_200_OK)
            except Exception as e:
                return Response(
                    {"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

    def post(self, request):
        """
        POST /api/roles/ - Crear un nuevo rol
        Body: {"nombre": "Admin", "descripcion": "Rol de administrador"}
        """
        try:
            serializer = RoleSerializer(data=request.data)

            if serializer.is_valid():
                # Crear el rol usando tu método existente
                role_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "descripcion": serializer.validated_data.get("descripcion"),
                }

                new_role = Role.create(role_data)

                # Retornar el rol creado
                response_serializer = RoleSerializer(new_role)
                return Response(
                    response_serializer.data, status=status.HTTP_201_CREATED
                )

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al crear rol: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def put(self, request, pk):
        """
        PUT /api/roles/{id}/ - Actualizar un rol completo
        Body: {"nombre": "Admin Updated", "descripcion": "Nueva descripción"}
        """
        try:
            # Verificar que el rol existe
            role = Role.get_by_id(pk)
            if not role:
                return Response(
                    {"error": "Role not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = RoleSerializer(data=request.data)

            if serializer.is_valid():
                # Actualizar el rol usando tu método existente
                role_data = {
                    "nombre": serializer.validated_data.get("nombre"),
                    "descripcion": serializer.validated_data.get("descripcion"),
                }

                Role.update(pk, role_data)

                # Obtener el rol actualizado
                updated_role = Role.get_by_id(pk)
                response_serializer = RoleSerializer(updated_role)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar rol: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def patch(self, request, pk):
        """
        PATCH /api/roles/{id}/ - Actualizar parcialmente un rol
        Body: {"descripcion": "Nueva descripción"}
        """
        try:
            # Verificar que el rol existe
            role = Role.get_by_id(pk)
            if not role:
                return Response(
                    {"error": "Role not found"}, status=status.HTTP_404_NOT_FOUND
                )

            serializer = RoleSerializer(data=request.data, partial=True)

            if serializer.is_valid():
                # Solo actualizar los campos enviados
                role_data = {}
                if "nombre" in serializer.validated_data:
                    role_data["nombre"] = serializer.validated_data["nombre"]
                if "descripcion" in serializer.validated_data:
                    role_data["descripcion"] = serializer.validated_data["descripcion"]

                Role.update(pk, role_data)

                # Obtener el rol actualizado
                updated_role = Role.get_by_id(pk)
                response_serializer = RoleSerializer(updated_role)

                return Response(response_serializer.data, status=status.HTTP_200_OK)

            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        except Exception as e:
            return Response(
                {"error": f"Error al actualizar rol: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

    def delete(self, request, pk):
        """
        DELETE /api/roles/{id}/ - Eliminar un rol
        """
        try:
            # Verificar que el rol existe
            role = Role.get_by_id(pk)
            if not role:
                return Response(
                    {"error": "Role not found"}, status=status.HTTP_404_NOT_FOUND
                )

            # Eliminar el rol
            Role.delete(pk)

            return Response(
                {"message": "Role deleted successfully"},
                status=status.HTTP_204_NO_CONTENT,
            )

        except Exception as e:
            return Response(
                {"error": f"Error al eliminar rol: {str(e)}"},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )

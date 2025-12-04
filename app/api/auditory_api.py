from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from app.api.serializers import AuditorySerializer
from app.models.Auditory import Auditory  # Esto importa la clase


class AuditoryAPIView(APIView):
    """API para crear, listar y obtener auditories"""

    def get(self, request, pk=None):
        if pk:
            # Obtener un solo registro
            try:
                auditory = Auditory.objects.get(pk=pk)
            except Exception as e:
                # Muestra el error real para debuggear
                return Response(
                    {"error": "Auditory not found", "detail": str(e)},
                    status=status.HTTP_404_NOT_FOUND,
                )
            serializer = AuditorySerializer(auditory)
            return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        # Crear un nuevo registro
        data = request.data.copy()
        # Capturar info básica automáticamente si no viene
        data.setdefault("method", request.method)
        data.setdefault("path", request.path)
        data.setdefault("user_agent", request.META.get("HTTP_USER_AGENT", ""))
        data.setdefault("ip_address", request.META.get("REMOTE_ADDR", ""))
        serializer = AuditorySerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status


class HomeAPIView(APIView):
    """Endpoint que devuelve un mensaje de home"""

    def get(self, request):
        return Response({"message": "home"}, status=status.HTTP_200_OK)

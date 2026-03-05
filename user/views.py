from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser, AllowAny
from django.contrib.auth import get_user_model
from .serializers import MyUserSerializer


class MyUserViewSet(viewsets.ModelViewSet):
    queryset = get_user_model().objects.all()
    serializer_class = MyUserSerializer

    def get_permissions(self):
        permission_classes = [AllowAny] if self.action in ['list', 'retrieve', 'create'] else [IsAdminUser]
        return [permission() for permission in permission_classes]

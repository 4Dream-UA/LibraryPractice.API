from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser, AllowAny
from .models import Book
from .serializers import BookSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_permissions(self):
        permission_classes = [AllowAny] if self.action in ['list', 'retrieve'] else [IsAdminUser]
        return [permission() for permission in permission_classes]

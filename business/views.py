from rest_framework import viewsets, mixins
from rest_framework.permissions import IsAdminUser, AllowAny, IsAuthenticated
from django.db.models import Q
from .models import Book, BorrowingOrder
from .serializers import BookSerializer, BorrowingSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

    def get_permissions(self):
        permission_classes = [AllowAny] if self.action in ['list', 'retrieve'] else [IsAdminUser]
        return [permission() for permission in permission_classes]


class BorrowingViewSet(
    mixins.ListModelMixin,
    mixins.RetrieveModelMixin,
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    viewsets.GenericViewSet
):
    serializer_class = BorrowingSerializer

    def get_permissions(self):
        if self.action in ["update", "partial_update"]:
            return [IsAdminUser()]
        return [IsAuthenticated()]

    def get_queryset(self):
        user = self.request.user
        queryset = BorrowingOrder.objects.all()

        if not user.is_staff:
            queryset = queryset.filter(user=user)

        user_id = self.request.query_params.get("user_id")
        if user.is_staff and user_id:
            queryset = queryset.filter(user_id=user_id)

        is_active_param = self.request.query_params.get("is_active")
        if is_active_param is not None:
            is_active_bool = is_active_param.lower() == "true"
            queryset = queryset.filter(actual_return_date__isnull=is_active_bool)

        return queryset.select_related("book", "user")

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

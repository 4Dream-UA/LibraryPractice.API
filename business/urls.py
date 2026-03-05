from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet, BorrowingViewSet

router = DefaultRouter()
router.register(r'book', BookViewSet, basename='book')
router.register(r'borrowing', BorrowingViewSet, basename='borrowing')

urlpatterns = [
    path('business/', include(router.urls)),
]

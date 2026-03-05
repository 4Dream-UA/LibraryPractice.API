from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BookViewSet


router = DefaultRouter()
router.register(r'business', BookViewSet, basename='business')

urlpatterns = [
    path('book/', include(router.urls)),
]

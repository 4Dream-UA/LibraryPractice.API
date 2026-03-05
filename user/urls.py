from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MyUserViewSet

router = DefaultRouter()
router.register(r'users', MyUserViewSet, basename='myuser')

urlpatterns = [
    path('', include(router.urls)),
]

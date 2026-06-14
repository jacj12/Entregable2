from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TramiteViewSet

router = DefaultRouter()
router.register(r'tramites', TramiteViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

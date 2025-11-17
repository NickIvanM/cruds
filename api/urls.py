from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItemViewSet

router = DefaultRouter()
router.register(r'records', ItemViewSet, basename='record')

urlpatterns = [
    path('', include(router.urls)),
]

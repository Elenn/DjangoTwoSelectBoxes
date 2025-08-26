from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GoogiesViewSet, UserGoogiesViewSet  

router = DefaultRouter()
router.register(r'googies', GoogiesViewSet, basename='googies') 
router.register(r'user-googies', UserGoogiesViewSet, basename='user-googies') 

urlpatterns = [
    path('', include(router.urls)), 
]
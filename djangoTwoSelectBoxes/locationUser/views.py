from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed
from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .serializers import GoogiesSerializer, UserGoogiesSerializer
from .models import Googies, UserGoogies  

class GoogiesViewSet(viewsets.ModelViewSet): 
    serializer_class = GoogiesSerializer
    queryset = Googies.objects.all()  
    #permission_classes = [IsAuthenticated]
 
class UserGoogiesViewSet(viewsets.ModelViewSet): 
    serializer_class = UserGoogiesSerializer
    queryset = UserGoogies.objects.all()  
    #permission_classes = [IsAuthenticated]
    
from rest_framework import serializers
from .models import Googies, UserGoogies 

class GoogiesSerializer(serializers.ModelSerializer): 
    class Meta:
        model = Googies
        fields = ['googiesId', 'googiesName']
        
class UserGoogiesSerializer(serializers.ModelSerializer):
    googiesName = serializers.SlugRelatedField(
        source='googiesId', # The foreign key on the UserGoogies model
        slug_field='googiesName', # The field on the Googies model to display
        queryset=Googies.objects.all() # Or use read_only=True
    )

    class Meta:
        model = UserGoogies
        fields = ('userId', 'googiesId', 'googiesName',)
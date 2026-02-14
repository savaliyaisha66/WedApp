from rest_framework import serializers
from wedint.models import AlbumTable

class AlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model=AlbumTable
        fields=('profile_id','name','cover_image')
        
class UpdateAlbumSerializer(serializers.ModelSerializer):
    class Meta:
        model=AlbumTable
        fields=('album_id','profile_id','name','cover_image')
from rest_framework import serializers
from wedint.models import AlbumMediaTable
       
class AlbumMediaSerializer(serializers.ModelSerializer):
    class Meta:
        model=AlbumMediaTable
        fields=('album_id','album_images')

    
class UpdateAlbumMediaSerializer(serializers.ModelSerializer):
    class Meta:
        model=AlbumMediaTable
        fields=('albumMedia_id','album_id','album_images')



class DeleteAlbumMediaSerializers(serializers.Serializer):
    # media_path_array=serializers.CharField(max_length=255)
    likes = serializers.IntegerField()
   

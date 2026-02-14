
from rest_framework import serializers
from wedint.models import UserTable, ProfileTable

class ProfileSerializer(serializers.ModelSerializer):
    bride_image=serializers.CharField(max_length=255,required=True)
    groom_image=serializers.CharField(max_length=255)
    class Meta:
        model = ProfileTable
        fields = ('email','bride_name','bride_image', 'groom_name', 'groom_image','wedding_date','isBride')
        
class UpdateProfileSerializer(serializers.ModelSerializer):
    bride_image=serializers.CharField(max_length=255)
    groom_image=serializers.CharField(max_length=255)
    class Meta:
        model = ProfileTable
        fields = ('profile_id','bride_name','bride_image', 'groom_name', 'groom_image','wedding_date','isBride')

class RemoveAddSerializer(serializers.Serializer):
    invitation_code=serializers.CharField(max_length=255)
    isAdRemoved=serializers.BooleanField(allow_null=True)
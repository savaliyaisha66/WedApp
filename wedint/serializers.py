from rest_framework import serializers
from .models import UserTable, ImageUploadTable
from django.contrib.auth.hashers import make_password

class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserTable
        fields = ('firstName','lastName','email', 'mobile', 'gender','password')

       
# class LoginSerializer(serializers.Serializer):
#     email = serializers.EmailField()
#     password = serializers.CharField(write_only=True)
#     class Meta:
#         model = UserTable
#         fields = ('email','password')
from rest_framework import serializers
from .models import UserTable

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

class FileSerializer(serializers.ModelSerializer):
    class Meta:
        model = ImageUploadTable
        fields = ('media_type','image')

    
    
    
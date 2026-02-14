from rest_framework import serializers
from wedint.models import AboutTable

class AboutSerializer(serializers.ModelSerializer):
    image=serializers.CharField(max_length=255)
    class Meta:
        model=AboutTable
        fields=('profile_id','title','image','description','story_type','date_of_birth','hobbies','occupation')

class UpdateAboutSerializer(serializers.ModelSerializer):
    image=serializers.CharField(max_length=255)
    class Meta:
        model=AboutTable
        fields=('about_id','profile_id','title','image','description','story_type','date_of_birth','hobbies','occupation')
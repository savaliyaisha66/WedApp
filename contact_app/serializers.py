from rest_framework import serializers
from wedint.models import ContactTable
       

class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactTable
        fields = ('name','phonenumber','image','comment','invitation_code',)

class UpdateContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactTable
        fields = ('contact_id','name','phonenumber','image','comment','invitation_code',)


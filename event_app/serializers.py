from rest_framework import serializers
from wedint.models import EventTable
       
class EventSerializer(serializers.ModelSerializer):
    # event_latitude = serializers.DecimalField(max_digits=100, decimal_places=10)
    # event_end_date = serializers.DecimalField(max_digits=100, decimal_places=10)
    event_latitude = serializers.FloatField()
    event_longitude = serializers.FloatField()
    event_start_date=serializers.CharField(max_length=56)
    event_end_date=serializers.CharField(max_length=56)
    class Meta:
        model = EventTable
        fields = ('invitation_code','event_name','event_image','event_address','event_start_date',
                'event_end_date','event_host_name','event_host_image','event_latitude','event_longitude',)        

class UpdateEventSerializer(serializers.ModelSerializer):
    event_start_date=serializers.CharField(max_length=56)
    event_end_date=serializers.CharField(max_length=56)
    class Meta:
        model = EventTable
        fields = ('event_id','invitation_code','event_name','event_image','event_address','event_start_date',
                'event_end_date','event_host_name','event_host_image','event_latitude','event_longitude',)        



from django.urls import path,include
from event_app.views import UpdateEvent,Event,Delete_event,Event_details_invitationCode

from . import views

urlpatterns = [
    path('Api/event/update', views.UpdateEvent.as_view(), name='Event'),
    path('Api/event/add', views.Event.as_view(), name='Event'),
    path('Api/event/delete', views.Delete_event.as_view(), name='delete_event_front'),
    path('Api/event/get', views.Event_details_invitationCode.as_view(), name='particular_events'),
     
]

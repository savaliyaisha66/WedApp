from django.urls import path,include
from contact_app.views import ContactAPI,UpdateContactAPI,Delete_contact,Contact_details_invitationCode

from . import views
urlpatterns = [
    path('Api/contact/add', views.ContactAPI.as_view(), name='Contact'),
    path('Api/contact/update', views.UpdateContactAPI.as_view(), name='Contact'),
    path('Api/contact/delete', views.Delete_contact.as_view(), name='delete_contact_front'),
    path('Api/contact/get', views.Contact_details_invitationCode.as_view(), name='Contact'),
]

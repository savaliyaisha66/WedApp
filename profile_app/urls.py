from django.urls import path,include
from profile_app.views import User_Profile,UpdateProfileSerializer,Profile_get,Delete_profile
from . import views
urlpatterns = [
    path('Api/Profile/add', views.User_Profile.as_view(), name='Profile'),
    path('Api/Profile/update', views.UpdateUserProfile.as_view(), name='Profile'),
    path('Api/Profile/get', views.Profile_get.as_view(), name='Profile'),
    path('Api/Profile/delete', views.Delete_profile.as_view(), name='Profile'),
    path('Api/Profile/RemoveAdd', views.RemoveAdd.as_view(), name='Profile')
]

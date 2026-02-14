from django.urls import path,include
# from rest_framework import routers
from album_app.views import Album,UpdateAlbum,DeleteAlbumAPI,Album_profile_id
from . import views

urlpatterns = [
 
    path('Api/album/add', views.Album.as_view(), name='Album'),
    path('Api/album/update', views.UpdateAlbum.as_view(), name='Album'),
    path('Api/album/delete', views.DeleteAlbumAPI.as_view(), name='DeleteMedia'),
    path('Api/album/get', views.Album_profile_id.as_view(), name='Album'),   
 
]

from django.urls import path,include
from albummedia_app.views import AlbumMediaAdd,UpdateAlbumMedia,DeleteImages,Check_album_media_exists,DeleteAlbumMediaAPI
from . import views
urlpatterns = [
    path('Api/albumMedia/add', views.AlbumMediaAdd.as_view(), name='AlbumMediaAdd'),  
    path('Api/albumMedia/update', views.UpdateAlbumMedia.as_view(), name='AlbumMediaAdd'),
    path('Api/albumMedia/deleteimages', views.DeleteImages.as_view(), name='DeleteAlbumMediaAPI'),
    path('Api/albumMedia/deleteAlbumMediaimage', views.DeleteAlbumMediaAPI.as_view(), name='DeleteAlbumMediaAPI'),
    path('Api/albuMedia/get', views.Check_album_media_exists.as_view(), name='particular_albummedia'),
   ]

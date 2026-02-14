from django.urls import path,include
from . import views
from about_app.views import About,UpdateAbout,Delete_about,About_profile_id
urlpatterns = [
   
    path('Api/about/add', views.About.as_view(), name='About'),
    path('Api/about/update', views.UpdateAbout.as_view(), name='About'),
    path('Api/about/delete', views.Delete_about.as_view(), name='delete_about_front'),
    path('Api/about/get', views.About_profile_id.as_view(), name='particular_about'),
   ]

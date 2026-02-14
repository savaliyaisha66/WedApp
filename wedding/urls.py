from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from wedint.views import indexPage
from rest_framework.authtoken import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('wedint.urls')),
    path('', include('profile_app.urls')),
    path('', include('about_app.urls')),
    path('', include('album_app.urls')),
    path('', include('albummedia_app.urls')),
    path('', include('contact_app.urls')),
    path('', include('event_app.urls')),
    path('index/', indexPage, name="index"),
    
   
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

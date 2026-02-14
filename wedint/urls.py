from django.urls import path,include
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView,TokenVerifyView
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    
    path('Api/Registration', views.User_Registration.as_view()),
    path('Api/Login', views.LoginView.as_view(), name="login"),
    path('Api/UploadMedia',views.UploadMedia.as_view(),name="imageupload"),
    path('Api/CreateInvitation', views.CreateInvitation.as_view(), name='CreateInvitation'),
    # get all data
    path('Api/GetAllDataofTables', views.GetAllDataofTablesWithToken.as_view(), name='GetAllDataofTablesWithToken'),
    path('Api/GetAllDataWithoutToken', views.GetAllDataWithoutToken.as_view(), name='GetAllDataWithoutToken'),
    path('Api/GetAllDataofAdmin', views.GetAllDataofAdmin.as_view(), name='GetAllDataofAdmin'),
    
    path('api-token/', include('rest_framework.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # path('Api/profile',views.ProfileView.as_view()),

]
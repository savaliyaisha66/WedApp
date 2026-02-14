from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractBaseUser
from django.contrib.auth.models import PermissionsMixin
from django.contrib.auth.models import BaseUserManager
from django.contrib.auth.hashers import make_password
from django.core.validators import FileExtensionValidator
from django.core.validators import RegexValidator
from phonenumbers import PhoneNumber

class UserManager(BaseUserManager):
    """Manager  for User Login"""

    def create_user(self, firstName, lastName, email, mobile, password, device_type=None, device_id=None, app_version=None,
                    fcm_key=None):
        if not mobile:
            raise ValueError('User must have a Mobile Number')
        email = self.normalize_email(email)
        user = self.model(firstName=firstName, lastName=lastName, email=email,password=password, mobile=mobile, device_type=device_type,
                          device_id=device_id, app_version=app_version, fcm_key=fcm_key )
          # <-- Add this line to hash the password
        # hashed_password = make_password(password)
        # user.set_password(hashed_password)
        user.is_staff = True
        user.set_password(password)
        user.save(using=self._db)
        return user


    def create_superuser(self, firstName, lastName, email, mobile, password, device_type, device_id, app_version, fcm_key):
        user = self.create_user(firstName, lastName, email, mobile, password, device_type, device_id, app_version, fcm_key)
        search_fields = ("mobile",)
        user.is_superuser = True
        user.is_staff = True
        user.save(using=self.db)   #self.db
        return user

class UserTable(AbstractBaseUser,PermissionsMixin):
    id= models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')
    firstName = models.CharField(max_length=254,null=True)
    lastName=models.CharField(max_length=254,null=True)
    mobile = models.CharField(max_length=100,null=True)
    countrycode = models.CharField(max_length=100, null=True)
    phonenumber = models.CharField(max_length=100, null=True)
    email = models.EmailField(unique=True)
    googleId = models.CharField(max_length=254, null=True)
    facebookId = models.CharField(max_length=254, null=True)
    password = models.CharField(max_length=254)
    device_type = models.CharField(max_length=254)
    device_id = models.CharField(max_length=254)
    app_version = models.CharField(max_length=254)
    fcm_key = models.CharField(max_length=254)
    gender = models.CharField(max_length=100, default="Male", null=True)
    isEmailVerified = models.BooleanField(default=False)
    isMobileVerified = models.BooleanField(default=False)
    isCreator = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=True)
    isAdRemoved = models.BooleanField(default=True)
    last_login = models.DateTimeField(default=timezone.now)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['firstName','lastName', 'mobile', 'device_type', 'device_id', 'app_version', 'fcm_key']

    def __str__(self):
        return self.email


class ProfileTable(models.Model):
    profile_id = models.CharField(primary_key=True,unique=True,max_length=56)
    id = models.ForeignKey(UserTable, on_delete=models.CASCADE)
    bride_name = models.CharField(max_length=254)
    bride_image = models.FileField()
    groom_name = models.CharField(max_length=254)
    groom_image = models.FileField()
    wedding_date = models.DateField()
    is_expired = models.BooleanField(default=False)  # The next day of the wedding day this will become true. By default this will be false. Here we need to run one cron job on the server which will chnage the status of this field.
    bride_invitation_code = models.CharField(max_length=254, unique=True)
    groom_invitation_code = models.CharField(max_length=254, unique=True)
    bride_invitation_link = models.CharField(max_length=254, unique=True)
    groom_invitation_link = models.CharField(max_length=254, unique=True)
    images = models.CharField(max_length=500, null=True)
    invitation_message = models.TextField(null=True, )
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)
    isBride=models.BooleanField()

    def __str__(self):
        return self.groom_name

class ImageUploadTable(models.Model):
    imageupload_id = models.CharField(primary_key=True,unique=True,max_length=56)
    media_type = models.CharField(max_length=254)
    image = models.FileField()
    video = models.FileField()
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

class AboutTable(models.Model):
    about_id = models.CharField(primary_key=True,unique=True,max_length=56)
    profile_id = models.ForeignKey(ProfileTable, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    story_type = models.CharField(max_length=180)
    image = models.CharField(max_length=256)
    description = models.TextField()
    date_of_birth = models.CharField(max_length=150, null=True)
    hobbies = models.CharField(max_length=254, null=True)
    occupation = models.CharField(max_length=254, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

class AlbumTable(models.Model):
    album_id = models.CharField(primary_key=True,unique=True,max_length=56)
    profile_id = models.ForeignKey(ProfileTable, on_delete=models.CASCADE)
    name = models.CharField(max_length=512)
    cover_image = models.CharField(max_length=254)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name


class AlbumMediaTable(models.Model):
    albumMedia_id = models.CharField(primary_key=True,unique=True,max_length=56)
    album_id = models.ForeignKey(AlbumTable, on_delete=models.CASCADE)
    # images=ArrayField(models.CharField(max_length=512), blank=True)
    album_images = models.CharField(max_length=150) #album_images
    media_type = models.CharField(max_length=150)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.media_type


class ContactTable(models.Model):
    contact_id =models.CharField(primary_key=True,unique=True,max_length=56)
    name = models.CharField(max_length=256)
    phonenumber = models.CharField(max_length=256)
    countrycode = models.CharField(max_length=100, null=True)
    image = models.CharField(max_length=256, null=True)
    comment = models.TextField(null=True)
    invitation_code = models.CharField(max_length=256)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name

 
class EventTable(models.Model):
    event_id = models.CharField(primary_key=True,unique=True,max_length=56)
    invitation_code = models.CharField(max_length=256)
    event_name = models.CharField(max_length=256)
    event_image = models.CharField(max_length=256)
    event_address = models.TextField()
    event_start_date = models.PositiveIntegerField()
    event_end_date = models.PositiveIntegerField(null=True)
    event_host_name = models.CharField(max_length=256, null=True)
    event_host_image = models.CharField(max_length=256, null=True)
    event_latitude = models.DecimalField(max_digits=100, decimal_places=20)
    event_longitude = models.DecimalField(max_digits=100, decimal_places=20)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(default=timezone.now)
    

    def __str__(self):
        return self.event_name
        



        
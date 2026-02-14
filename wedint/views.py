from rest_framework import status, generics,filters 
from .serializers import UserRegisterSerializer
from .models import UserTable
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK, HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND,HTTP_400_BAD_REQUEST, HTTP_409_CONFLICT, HTTP_403_FORBIDDEN, HTTP_500_INTERNAL_SERVER_ERROR
from django.db.models import Q
from .import_view import *
from django.contrib.auth.hashers import make_password,check_password

from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import AllowAny
# from .serializers import UserLoginSerializer


class User_Registration(generics.GenericAPIView):
   
    serializer_class = UserRegisterSerializer
    
    def post(self, request,):
        firstName = request.data.get('firstName', None)
        lastName = request.data.get('lastName', None)
        email = request.data.get('email', None)
        mobile = request.data.get('mobile',None)
        gender = request.data.get('gender',None)
        password = request.data.get('password',None)
        hashed_password = make_password(password)
        

        if not firstName:
            return Response({"Status": False, "message": "Please enter your first name."}, status=HTTP_200_OK)
        if not lastName:
            return Response({"Status": False, "message": "Please enter your last name."}, status=HTTP_200_OK)
        if not email:
            return Response({"Status": False, "message": "Please enter your email."}, status=HTTP_200_OK)
        if not mobile:
            return Response({"Status": False, "message": "Please enter your mobile number."}, status=HTTP_200_OK)
        if not gender:
            return Response({"Status": False, "message": "Please select gender."}, status=HTTP_200_OK)

        if len(firstName) > 254:
            return Response({"Status": False, "message": "Please enter a valid value."}, status=HTTP_200_OK)
        if len(lastName) > 254:
            return Response({"Status": False, "message": "Please enter a valid value."}, status=HTTP_200_OK)

        validMobile = phonenumbers.parse(mobile, None)
        valid_mobile = phonenumbers.is_valid_number(validMobile)
        countrycode = validMobile.country_code
        country_code = "+" + str(countrycode)
        phonenumber = validMobile.national_number 
            
        query_get_user = UserTable.objects.filter(email=email)

        if query_get_user.exists():
           
            id = UserTable.objects.get(email=email).id
            query_check_registered = ProfileTable.objects.filter(id=id)

            if query_check_registered:
                queryUpdateUserDetail = UserTable.objects.filter(id=id).update(
                    firstName=firstName, lastName=lastName, gender=gender, email=email, mobile=mobile, phonenumber=phonenumber, countrycode=country_code,password=hashed_password)
                return Response({"Status": True, "message": "User register successfully", "isUserRegistered": True, 
                                "isProfileComplete": True}, status=HTTP_200_OK)
            else:
                queryUpdateUserDetail = UserTable.objects.filter(id=id).update(
                    firstName=firstName, lastName=lastName, gender=gender, email=email, mobile=mobile, phonenumber=phonenumber, countrycode=country_code,password=hashed_password)
                return Response({"Status": True, "message": "User register successfully", "isUserRegistered": True, 
                                "isProfileComplete": False}, status=HTTP_200_OK)
            
        else:
            user = UserTable.objects.create(email=email, firstName=firstName, lastName=lastName, mobile=mobile,gender=gender, password=hashed_password,phonenumber=phonenumber, countrycode=country_code)
            serializer = self.serializer_class(user)
            user.save()
            return Response({"Status": True, "message": "User registered successfully", "isUserRegistered": True, "isProfileComplete": False}, status=HTTP_200_OK)

from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status
# from .serializers import UserLoginSerializer
from .serializers import LoginSerializer

class LoginView(generics.GenericAPIView):
    serializer_class = LoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            email = request.data.get('email')
            password = request.data.get('password')
            user = UserTable.objects.filter(email=email).first()
            if not user or not check_password(password, user.password):
                return Response({'error': 'Invalidd email or password'}, status=status.HTTP_401_UNAUTHORIZED)
            try:
                token = Token.objects.get(user=user)
            except Token.DoesNotExist:
                refresh = RefreshToken.for_user(user)
                token = Token.objects.create(user=user, key=str(refresh))
            else:
                refresh = RefreshToken(token.key)
                
            response_data = {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
            return Response(response_data, status=status.HTTP_200_OK)


class UploadMedia(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated,]
    parser_classes=[MultiPartParser ,FormParser, ]
    serializer_class=FileSerializer
    
    def post(self, request):
        media_type = request.POST.get('media_type', None)
        
        if not media_type:
            return Response({"Status": False, "message": "Please, Enter media/image."}, status=HTTP_200_OK)
        
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        base_path = settings.MEDIA_ROOT + '/' + str(get_token_to_id)
        if not os.path.exists(base_path):
            os.mkdir(base_path)
        if not os.path.exists(base_path):
            os.mkdir(base_path)

        if media_type == "image":
            image = request.FILES.get('image')
            if not image:
                return Response({"Status": False, "message": "Please, Upload Image."}, status=HTTP_200_OK)
            milli_sec = int(round(time.time() * 1000))
            image_name = str(milli_sec) + ".jpg"
            with open(str(base_path) + '/' + image_name, 'wb+') as destination:
                for chunk in image.chunks():
                    destination.write(chunk)
                destination.close()
            return Response({"Status": True, "message": "File uploaded successfully","data": {"path": 
                            "media/" + str(id) + "/" + image_name, "type": media_type}}, status=HTTP_200_OK)
           
        if media_type == "video":
            video = request.FILES.get('video')
            if not video:
                return Response({"Status": False, "message": "Please, Upload Video."}, status=HTTP_200_OK)
            milli_sec = int(round(time.time() * 1000))
            video_name = str(milli_sec) + ".mp4"
          
            with open(str(base_path) + '/' + video_name, 'wb+') as destination:
                for chunk in video.chunks():
                    destination.write(chunk)
                destination.close()
            return Response({"Status": True, "message": "File uploaded successfully", "data": {"path": 
                            "media/" + str(id) + "/" + video_name, "type": media_type}}, status=HTTP_200_OK)
           
        else:
            return Response({"Status": False, "message": "Enter valid file media."}, status=HTTP_200_OK)

class CreateInvitation(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated])
    # profileid=openapi.Parameter('profileid',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    
    def post(self, request):
        profileid = request.query_params.get('profile_id', None)
        if not profileid:
            return Response({"Status": False, "message": "Please, Enter Profile id"}, status=HTTP_200_OK)

        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id 
        query_get_user = UserTable.objects.get(id=get_token_to_id)

        checkProfileExists = ProfileTable.objects.filter(profile_id=profileid).exists()

        if checkProfileExists:
            getInvitationCode = ProfileTable.objects.get(profile_id=profileid)

            base_path = settings.MEDIA_ROOT + '/' + str(get_token_to_id)
            if not os.path.exists(base_path):
                os.mkdir(base_path)
            get_profile_data=ProfileTable.objects.get(profile_id=profileid)
            image_path ="media/dummy_images/home/couple_9.jpg"
            base_path = settings.MEDIA_ROOT + '/' + str(get_token_to_id)
            if not os.path.exists(base_path):
                os.mkdir(base_path)
            
            createHomeInvitation(get_token_to_id, profileid)
            time.sleep(1/1000)
            createAboutInvitation(get_profile_data, get_token_to_id, profileid)
            time.sleep(1/1000)
            getalbumData = createAlbumAndAlbumMediaInvitation(profileid, get_token_to_id)
            time.sleep(1/1000)
            createEventInvitation(getInvitationCode.bride_invitation_code, get_token_to_id, getInvitationCode.groom_invitation_code, True, )
            createEventInvitation(getInvitationCode.bride_invitation_code, get_token_to_id, getInvitationCode.groom_invitation_code, False, )
            time.sleep(1/1000)
            createContactInvitation(query_get_user, getInvitationCode, True)
            createContactInvitation(query_get_user, getInvitationCode, False)

            get_profile = ProfileTable.objects.get(profile_id=profileid)
            get_about = AboutTable.objects.filter(profile_id_id=profileid).values('about_id','profile_id', 'title', 'story_type',
                                                                                'image', 'description', 'date_of_birth', 'hobbies', 
                                                                                'occupation')

            geteventData =  EventTable.objects.filter(Q(invitation_code=getInvitationCode.groom_invitation_code) | 
                                    Q(invitation_code=getInvitationCode.bride_invitation_code)).values('event_id', 'invitation_code',
                                    'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                    'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')

            getcontactData = ContactTable.objects.filter(Q(invitation_code=getInvitationCode.groom_invitation_code) | 
                                    Q(invitation_code=getInvitationCode.bride_invitation_code)).values('contact_id','invitation_code', 'name',
                                    'phonenumber','countrycode','image','comment').order_by('-created_at')
            
            return Response({"Status": True,
                            "isAdmin":True,
                            "profile": {
                                "profile_id": get_profile.profile_id,
                                "bride_name": get_profile.bride_name,
                                "bride_image": str(get_profile.bride_image),
                                "groom_name": get_profile.groom_name,
                                "groom_image": str(get_profile.groom_image),
                                "wedding_date": get_profile.wedding_date,
                                "isBride":get_profile.isBride,
                                "bride_invitation_code": get_profile.bride_invitation_code,
                                "groom_invitation_code": get_profile.groom_invitation_code,
                                "bride_invitation_link": get_profile.bride_invitation_link,
                                "groom_invitation_link": get_profile.groom_invitation_link,
                                "id": query_get_user.id,
                                "phonenumber": query_get_user.phonenumber,
                                "countrycode":query_get_user.countrycode,
                                "user_email": query_get_user.email,
                            },
                            "home":{"invitation_message":get_profile.invitation_message,
                                    "images":get_profile.images,
                                    "wedding_date":get_profile.wedding_date},
                            "about":get_about,
                            "contacts": getcontactData,
                            "events": geteventData,
                            "album": getalbumData}, status=HTTP_200_OK)

        else:
            return Response({"Status": False, "message": "Profile not found !"}, status=HTTP_200_OK)                                

def createHomeInvitation(get_token_to_id, profileid):
    home_milli_sec = int(round(time.time() * 1000))
    homeimage_name = str(home_milli_sec) + ".jpg"
    home_image = shutil.copy(str(settings.BASE_DIR) + '/media/dummy_images/home/h1.jpg', 'media/' + str(get_token_to_id) + '/' + homeimage_name)
    
    invitation_message = "To share our happiness on this auspicious day please join us for the wedding ceremony."
    query_add_home = ProfileTable.objects.filter(profile_id=profileid).update(images=home_image, invitation_message=invitation_message)

def createAboutInvitation(get_profile_data, get_token_to_id, profileid):
    milli_sec = int(round(time.time() * 1000))
    aboutimage_name = str(milli_sec) + ".jpg"

    abouts=[{"story_type":"groom","title":get_profile_data.groom_name,"image":get_profile_data.groom_image,
            "description":"We are so looking forward to starting this new chapter together, and cant wait to celebrate with all of our favourite people.",
            "date_of_birth":"","hobbies":"","occupation":""},
            {"story_type":"bride","title":get_profile_data.bride_name,"image":get_profile_data.bride_image,
            "description":"We are so looking forward to starting this new chapter together, and cant wait to celebrate with all of our favourite people.",
            "date_of_birth":"","hobbies":"","occupation":""},
            {"story_type":"ourstory","title":"Our Story","image":shutil.copy(str(settings.BASE_DIR) + '/media/dummy_images/home/ourstory.png', 'media/' + str(get_token_to_id) + '/' + aboutimage_name),
            "description":"We are so looking forward to starting this new chapter together, and cant wait to celebrate with all of our favourite people.",
            "date_of_birth":"","hobbies":"","occupation":""}]
    for about in abouts:
        size = 12
        chars = string.digits + string.ascii_lowercase 
        about_id ="about" + ''.join(random.choice(chars) for _ in range(size))
        about_image=about['image']
        title=about['title']
        story_type=about['story_type']
        description=about['description']
        date_of_birth=about['date_of_birth']
        hobbies=about['hobbies']
        occupation=about['occupation']
        query_about=AboutTable.objects.create(about_id=about_id,profile_id_id=profileid,image=about_image,
                                            title=title,story_type=story_type,description=description,
                                            date_of_birth=date_of_birth,hobbies=hobbies,occupation=occupation)

def createAlbumAndAlbumMediaInvitation(profileid, get_token_to_id):

    album_milli_sec = int(round(time.time() * 1000))
    albumimage_name = str(album_milli_sec) + ".jpg"
    time.sleep(1/1000)
    album2_milli_sec = int(round(time.time() * 1000))
    album2image_name = str(album2_milli_sec) + ".jpg"
    time.sleep(1/1000)
    album1_milli_sec = int(round(time.time() * 1000))
    albumMedia1image_name = str(album1_milli_sec) + ".jpg"
    time.sleep(1/1000)                                 
    album2_milli_sec = int(round(time.time() * 1000))
    albumMedia2image_name = str(album2_milli_sec) + ".jpg"
    time.sleep(1/1000)                                 
    album3_milli_sec = int(round(time.time() * 1000))
    albumMedia3image_name = str(album3_milli_sec) + ".jpg"
    time.sleep(1/1000)                                 
    album4_milli_sec = int(round(time.time() * 1000))
    albumMedia4image_name = str(album3_milli_sec) + ".jpg"
    time.sleep(1/1000)                                 
    album5_milli_sec = int(round(time.time() * 1000))
    albumMedia5image_name = str(album4_milli_sec) + ".jpg"
    
    albums=[{"name":"Pre-Wedding","cover_image":shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/pre-wed3.jpg', 'media/'+str(get_token_to_id) + "/" + albumimage_name )}]
    images=[{"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/pre-wed1.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia1image_name),"media_type":"image"},
                {"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/pre-wed2.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia2image_name ),"media_type":"image"},
                {"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/pre-wed3.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia3image_name),"media_type":"image"},
                {"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/pre-wed4.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia4image_name),"media_type":"image"},
                {"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/pre-wed5.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia5image_name),"media_type":"image"}]
    for album in albums:      
        size = 12
        chars = string.digits + string.ascii_lowercase 
        album_id ="album" + ''.join(random.choice(chars) for _ in range(size))
        name=album['name']
        cover_image=album['cover_image']
        query_create_album_data = AlbumTable.objects.create(album_id=album_id,profile_id_id=profileid,name=name, cover_image=cover_image)
        for album_images in images:
            media_type = album_images['media_type']
            image_path = album_images['image_path']
            size = 12
            chars = string.digits + string.ascii_lowercase 
            albumMedia_id ="albumMedia" + ''.join(random.choice(chars) for _ in range(size))
            
            query_create_albumMedia = AlbumMediaTable.objects.create(albumMedia_id=albumMedia_id,album_id_id=album_id, album_images=image_path,media_type=media_type)
            
            add_album_data = []
            get_album = AlbumTable.objects.filter(profile_id_id=profileid).values('album_id', 'name', 'cover_image', 'profile_id').order_by('-created_at')
            for i in get_album:
                get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id').order_by('-created_at')
                
                i.__setitem__('albumMedia', get_albumMedia)
                add_album_data.append(i)
    time.sleep(1/1000)                                 
    album6_milli_sec = int(round(time.time() * 1000))
    albumMedia6image_name = str(album6_milli_sec) + ".jpg"
    time.sleep(1/1000)                                 
    album7_milli_sec = int(round(time.time() * 1000))
    albumMedia7image_name = str(album7_milli_sec) + ".jpg"
    time.sleep(1/1000)                                 
    album8_milli_sec = int(round(time.time() * 1000))
    albumMedia8image_name = str(album8_milli_sec) + ".jpg"
    Albuma=[{"name":"Trip","cover_image":shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/trip4.jpg', 'media/'+str(get_token_to_id) + "/" + album2image_name )}]
    Images=[{"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/trip1.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia6image_name),"media_type":"image"},
                {"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/trip2.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia7image_name ),"media_type":"image"},
                {"image_path": shutil.copy(settings.BASE_DIR+'/media/dummy_images/album_images/trip4.jpg', 'media/'+str(get_token_to_id) + "/" + albumMedia8image_name),"media_type":"image"},
            ]
    for a in Albuma:      
        size = 12
        chars = string.digits + string.ascii_lowercase 
        album_id ="album" + ''.join(random.choice(chars) for _ in range(size))
        name=a['name']
        cover_image=a['cover_image']
        query_create_album_data = AlbumTable.objects.create(album_id=album_id,profile_id_id=profileid,name=name, cover_image=cover_image)
        for album_images in Images:
            media_type = album_images['media_type']
            image_path = album_images['image_path']
            size = 12
            chars = string.digits + string.ascii_lowercase 
            albumMedia_id ="albumMedia" + ''.join(random.choice(chars) for _ in range(size))
            
            query_create_albumMedia = AlbumMediaTable.objects.create(albumMedia_id=albumMedia_id,album_id_id=album_id, album_images=image_path,media_type=media_type)
            
            add_album_data = []
            get_album = AlbumTable.objects.filter(profile_id_id=profileid).values('album_id', 'name', 'cover_image', 'profile_id').order_by('-created_at')
            for i in get_album:
                get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id').order_by('-created_at')
                
                i.__setitem__('albumMedia', get_albumMedia)
                add_album_data.append(i)

    return add_album_data

def createEventInvitation(brideInvitationCode, get_token_to_id, groomInvitationCode, isBride):
    event_milli_sec = int(round(time.time() * 1000))
    eventimage_name = str(event_milli_sec) + ".jpg"
    time.sleep(1/1000)
    event_milli_sec = int(round(time.time() * 1000))
    eventimage_name2 = str(event_milli_sec) + ".jpg"
    time.sleep(1/1000)
    host_milli_sec = int(round(time.time() * 1000))
    hostimage_name = str(host_milli_sec) + ".jpg"
    gmt = time.gmtime() 
    event_end_date=calendar.timegm(gmt)

    if isBride == True:
        events=[{"event_name":"Mehndi","event_image":shutil.copy(settings.BASE_DIR+'/media/dummy_images/event_images/mehndi.jpg', 'media/'+str(get_token_to_id) + "/" + eventimage_name )
            ,"event_address":"Sardar Patel Ring Rd, Near Torrent Power Sub Station, Odhav Industrial Estate, Odhav, Ahmedabad, Gujarat",
            "event_start_date":event_end_date,"event_host_name":"Ketanbhai","event_host_image":shutil.copy('media/dummy_images/contact_images/bride_father.jpg', 'media/'+str(get_token_to_id) + "/" + hostimage_name )
            ,"event_latitude":"62.6788402000","event_longitude":"72.6710508000"},
            {"event_name":"Mandap","event_image":shutil.copy(settings.BASE_DIR+'/media/dummy_images/event_images/mandap.jpg', 'media/'+str(get_token_to_id) + "/" + eventimage_name2 )
            ,"event_address":"Sardar Patel Ring Rd, Near Torrent Power Sub Station, Odhav Industrial Estate, Odhav, Ahmedabad, Gujarat",
            "event_start_date":event_end_date,"event_host_name":"","event_host_image":""
            ,"event_latitude":"62.6788402000","event_longitude":"72.6710508000"}]
        invitation_code = brideInvitationCode
    elif isBride == False:
        events=[{"event_name":"Barat","event_image":shutil.copy(settings.BASE_DIR+'/media/dummy_images/event_images/Barat.jpg', 'media/'+str(get_token_to_id) + "/" + eventimage_name )
                ,"event_address":"Sardar Patel Ring Rd, Near Torrent Power Sub Station, Odhav Industrial Estate, Odhav, Ahmedabad, Gujarat",
                "event_start_date":event_end_date,"event_host_name":"Chetanbhai","event_host_image":shutil.copy('media/dummy_images/contact_images/bride_father.jpg', 'media/'+str(get_token_to_id) + "/" + hostimage_name )
                ,"event_latitude":"62.6788402000","event_longitude":"72.6710508000"},
                {"event_name":"Mandap","event_image":shutil.copy(settings.BASE_DIR+'/media/dummy_images/event_images/mandap.jpg', 'media/'+str(get_token_to_id) + "/" + eventimage_name2 )
                ,"event_address":"Sardar Patel Ring Rd, Near Torrent Power Sub Station, Odhav Industrial Estate, Odhav, Ahmedabad, Gujarat",
                "event_start_date":event_end_date,"event_host_name":"","event_host_image":""
                ,"event_latitude":"62.6788402000","event_longitude":"72.6710508000"}]
        invitation_code = groomInvitationCode  

    for event in events:
        size = 12
        chars = string.digits + string.ascii_lowercase 
        event_id ="event" + ''.join(random.choice(chars) for _ in range(size))
        event_name= event['event_name']
        event_image=event['event_image']
        event_address= event['event_address']
        event_start_date= event['event_start_date']
        gmt = time.gmtime() 
        event_end_date=calendar.timegm(gmt)
        event_host_name= event['event_host_name']
        event_host_image= event['event_host_image']
        event_latitude= event['event_latitude']
        event_longitude=event['event_longitude']
        query_event=EventTable.objects.create(event_id=event_id,invitation_code=invitation_code, event_name=event_name,
                                                        event_image=event_image, event_address=event_address,
                                                        event_start_date=event_start_date, event_end_date=event_end_date,
                                                        event_host_name=event_host_name,
                                                        event_host_image=event_host_image,
                                                        event_latitude=event_latitude, event_longitude=event_longitude)
        add_event_startdate=[]

        get_event=EventTable.objects.filter(invitation_code=invitation_code).values('event_id', 'invitation_code',
                                                                                        'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                        'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
        for i in get_event:
            event_start_date=Event_start_date(i["event_start_date"])
            get_event_query = EventTable.objects.filter(invitation_code=i['invitation_code']).values('event_id', 'invitation_code',
                                                                                        'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                        'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
            i.__setitem__('event_start_date', event_start_date)
            add_event_startdate.append(i)
        add_event=[]
        for i in add_event_startdate:
            event_end_date=Event_start_date(i["event_end_date"])
            get_event_query = EventTable.objects.filter(invitation_code=i['invitation_code']).values('event_id', 'invitation_code',
                                                                                        'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                        'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
            i.__setitem__('event_end_date', event_end_date)
            add_event.append(i)
    
    return add_event

def createContactInvitation(query_get_user, getInvitationCode, isBride):
    size = 12
    chars = string.digits + string.ascii_lowercase 
    contact_id ="contact" + ''.join(random.choice(chars) for _ in range(size))
    name=query_get_user.firstName
    if isBride == True:
        contact_image=getInvitationCode.bride_image
        invitation_code = getInvitationCode.bride_invitation_code
    elif isBride == False:
        contact_image=getInvitationCode.groom_image
        invitation_code = getInvitationCode.groom_invitation_code

    phonenumber=query_get_user.phonenumber
    countrycode=query_get_user.countrycode

    if phonenumber == None:
        phonenumber = "9876543210"
        countrycode = "+91"
    else:
        phonenumber = phonenumber
        countrycode = countrycode
    comment="Your presence on our special day is the greatest present of all!"
    query_contact = ContactTable.objects.create(contact_id=contact_id,invitation_code=invitation_code,name=name,
                                    phonenumber=phonenumber,countrycode=countrycode,image=contact_image,comment=comment)

###################################################################### Get all data using invitation code ######################################################################
class GetAllDataofTablesWithToken(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated, ])
    invitationCode=openapi.Parameter('invitationCode',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
   
    def get(self, request):
        
        invitation_code = request.query_params.get('invitationCode', None)
        if not invitation_code:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id

        # isBrideVariable = ""
        query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
        query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code

        
        # if query_bride_code_check.isBride == True:
        #     isBrideVariable = True
        # else:
        #     isBrideVariable = False


        if str(invitation_code)==str(query_groom_code_check):
            query_check_profile_id = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
            get_profile = ProfileTable.objects.get(pk=query_check_profile_id)
            
            #############################################################event###################################
            query_get_user = UserTable.objects.get(id=get_token_to_id)
            get_album = AlbumTable.objects.filter(profile_id=get_profile.profile_id).values('album_id', 'name', 
                                                                                            'cover_image', 'profile_id')
           
            add_album_data = []

            get_album = AlbumTable.objects.filter(profile_id_id=query_check_profile_id).values('album_id', 'name', 
                                                                                        'cover_image', 'profile_id')


            for i in get_album:
                get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id')
                i.__setitem__('AlbumMedia', get_albumMedia)
                add_album_data.append(i)
            return Response({"Status": True, "message": "Fetch all Data successfully.","isAdmin":True,
                            "profile": {
                                "profile_id": get_profile.profile_id,
                                "bride_name": get_profile.bride_name,
                                "bride_image": str(get_profile.bride_image),
                                "groom_name": get_profile.groom_name,
                                "groom_image": str(get_profile.groom_image),
                                "wedding_date": get_profile.wedding_date,
                                # "isBride":False,
                                "isBride": get_profile.isBride,
                                "bride_invitation_code": query_bride_code_check,
                                "groom_invitation_code": query_groom_code_check,
                                "bride_invitation_link": get_profile.bride_invitation_link,
                                "groom_invitation_link": get_profile.groom_invitation_link,
                                "id": query_get_user.id,
                                "phonenumber": query_get_user.phonenumber,
                                "countrycode":query_get_user.countrycode,
                                "user_email": query_get_user.email,
                            },
                            "home":{"invitation_message":get_profile.invitation_message,
                                    "images":get_profile.images,
                                    "wedding_date":get_profile.wedding_date},
                            "about": About_data(request),
                            "album":  Album_data(request),
                            "contacts": Contact_Data_invitationcode(request,invitation_code),
                            "events": Event_Data_invitationcode(request,invitation_code),
                            }, status=HTTP_200_OK)

            
        elif str(invitation_code)==str(query_bride_code_check):
            query_check_profile_id = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
            get_profile = ProfileTable.objects.get(pk=query_check_profile_id)
            query_get_user = UserTable.objects.get(id=get_token_to_id)
            get_album = AlbumTable.objects.filter(profile_id=get_profile.profile_id).values('album_id', 'name', 
                                                                                            'cover_image', 'profile_id')
            
            add_album_data = []
            get_album = AlbumTable.objects.filter(profile_id=query_check_profile_id).values('album_id', 'name', 
                                                                                        'cover_image', 'profile_id')
                                                            
            for i in get_album:
                get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id')
                i.__setitem__('AlbumMedia', get_albumMedia)
                add_album_data.append(i)
            return Response({"Status": True, "message": "Fetch all Data successfully.","isAdmin":True,
                            "profile": {
                                "profile_id": get_profile.profile_id,
                                "bride_name": get_profile.bride_name,
                                "bride_image": str(get_profile.bride_image),
                                "groom_name": get_profile.groom_name,
                                "groom_image": str(get_profile.groom_image),
                                "wedding_date": get_profile.wedding_date,
                                # "isBride":True,
                                "isBride": get_profile.isBride,
                                "bride_invitation_code": get_profile.bride_invitation_code,
                                "groom_invitation_code": get_profile.groom_invitation_code,
                                "bride_invitation_link": get_profile.bride_invitation_link,
                                "groom_invitation_link": get_profile.groom_invitation_link,
                                "id": query_get_user.id,
                                "phonenumber": query_get_user.phonenumber,
                                "countrycode":query_get_user.countrycode,
                                "user_email": query_get_user.email,
                            },
                            "home":{"invitation_message":get_profile.invitation_message,
                                    "images":get_profile.images,
                                    "wedding_date":get_profile.wedding_date},
                            "about": About_data(request),
                            "album": Album_data(request),
                            "contacts":  Contact_Data_invitationcode(request,invitation_code),
                            "events": Event_Data_invitationcode(request,invitation_code),
                            }, status=HTTP_200_OK)
            
            
        else :
            return Response({"Status": False, "message": "Invitation does not exists !"}, status=HTTP_200_OK)
class GetAllDataWithoutToken(generics.GenericAPIView):
    permission_classes=[permissions.AllowAny, ]
    invitationCode=openapi.Parameter('invitationCode',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    @swagger_auto_schema(tags=["GetAllData"],operation_summary="get all data using invitation code",manual_parameters=[invitationCode])
    def get(self, request):
        
        invitation_code = request.query_params.get('invitationCode', None)
        if not invitation_code:
            return Response({"Status": False, "message": "Invitation does not exists !"}, status=HTTP_200_OK)

        isBrideVariable = ""

        query_check_profile_id_exists = ProfileTable.objects.filter(Q(bride_invitation_code=invitation_code) |
                                                                        Q(groom_invitation_code=invitation_code))
        if  query_check_profile_id_exists:
            query_check_profile_id = ProfileTable.objects.get(Q(bride_invitation_code=invitation_code) |
                                                                        Q(groom_invitation_code=invitation_code)).profile_id

            get_profile = ProfileTable.objects.get(pk=query_check_profile_id)

            if invitation_code == get_profile.bride_invitation_code:
                isBrideVariable = True
            else:
                isBrideVariable = False

            ######################################################## about #################################
            get_about = AboutTable.objects.filter(profile_id_id=query_check_profile_id).values('about_id','profile_id',  'title', 'story_type',
                'image', 'description', 'date_of_birth', 'hobbies', 'occupation')

            groom_data=[]
            bride_data={}
            ourstory_data={}
            for i in get_about:
                if str(i['story_type'])==str("groom"):
                    get_groom=AboutTable.objects.filter(Q(profile_id_id=get_profile.profile_id) and Q(story_type="groom")).values('about_id','profile_id','title',
                                                                                                                    'image',
                                                                                                                    'description',
                                                                                                                    'story_type',
                                                                                                                    'date_of_birth',
                                                                                                                    'occupation',
                                                                                                                    'hobbies')
                    groom_data.append(i)
                if str(i['story_type'])==str("bride"):
                    get_groom=AboutTable.objects.filter(Q(profile_id_id=get_profile.profile_id) and Q(story_type="bride")).values('about_id','profile_id','title',
                                                                                                                    'image',
                                                                                                                    'description',
                                                                                                                    'story_type',
                                                                                                                    'date_of_birth',
                                                                                                                    'occupation',
                                                                                                                    'hobbies')
                    bride_data.update(i)
                if str(i['story_type'])==str("ourstory"):
                    get_groom=AboutTable.objects.filter(Q(profile_id_id=get_profile.profile_id) and Q(story_type="ourstory")).values('about_id','profile_id','title',
                                                                                                                    'image',
                                                                                                                    'description',
                                                                                                                    'story_type',
                                                                                                                    'date_of_birth',
                                                                                                                    'occupation',
                                                                                                                    'hobbies')
                    ourstory_data.update(i)
            groom_data.append(bride_data)
            groom_data.append(ourstory_data)
            
            ###############################################about
            get_contact = ContactTable.objects.filter(invitation_code=invitation_code).values(
                            'contact_id', 'name', 'phonenumber','countrycode', 'image', 'comment', 'invitation_code').order_by('-created_at')
            
            ####################################################event###########################################
            add_event_startdate=[]

            get_event=EventTable.objects.filter(invitation_code=invitation_code).values('event_id', 'invitation_code',
                                                                                            'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                            'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
            for i in get_event:
                event_start_date=Event_start_date(i["event_start_date"])
                get_event_query = EventTable.objects.filter(invitation_code=i['invitation_code']).values('event_id', 'invitation_code',
                                                                                            'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                            'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
                i.__setitem__('event_start_date', event_start_date)
                add_event_startdate.append(i)
            add_event=[]
            for i in add_event_startdate:
                event_end_date=Event_start_date(i["event_end_date"])
                get_event_query = EventTable.objects.filter(invitation_code=i['invitation_code']).values('event_id', 'invitation_code',
                                                                                            'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                            'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
                i.__setitem__('event_end_date', event_end_date)
                add_event.append(i)
            #############################################################event###################################
            query_get_user=ProfileTable.objects.get(Q(bride_invitation_code=invitation_code) |
                                                                        Q(groom_invitation_code=invitation_code)).id
            get_home = ProfileTable.objects.filter(profile_id=query_check_profile_id).values('invitation_message', 'images')
            
            add_album_data = []
            get_album = AlbumTable.objects.filter(profile_id=query_check_profile_id).values('album_id', 'name', 
                                                                                        'cover_image', 'profile_id').order_by('-created_at')
                                                            
            for i in get_album:
                get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id').order_by('-created_at')
                i.__setitem__('AlbumMedia', get_albumMedia)
                add_album_data.append(i)
            return Response({"Status": True, "message": "Fetch all Data successfully.","isAdmin":True,
                            "profile": {
                                "profile_id": get_profile.profile_id,
                                "bride_name": get_profile.bride_name,
                                "bride_image": str(get_profile.bride_image),
                                "groom_name": get_profile.groom_name,
                                "groom_image": str(get_profile.groom_image),
                                "wedding_date": get_profile.wedding_date,
                                "isBride": isBrideVariable,
                                "bride_invitation_code": get_profile.bride_invitation_code,
                                "groom_invitation_code": get_profile.groom_invitation_code,
                                "bride_invitation_link": get_profile.bride_invitation_link,
                                "groom_invitation_link": get_profile.groom_invitation_link,
                                "id": query_get_user.id,
                                "phonenumber": query_get_user.phonenumber,
                                "countrycode":query_get_user.countrycode,
                                "user_email": query_get_user.email,
                            },
                            "home":{"invitation_message":get_profile.invitation_message,
                                    "images":get_profile.images,
                                    "wedding_date":get_profile.wedding_date},
                            "about": groom_data,
                            "album": add_album_data,
                            "contacts": get_contact,
                            "events": add_event,
                            }, status=HTTP_200_OK)
        else :
            return Response({"Status": False, "message": "Invitation does not exists !"}, status=HTTP_200_OK)
            
class GetAllDataofAdmin(generics.GenericAPIView):
    permission_classes([permissions.AllowAny, ])
    invitationCode=openapi.Parameter('invitationCode',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    @swagger_auto_schema(tags=["GetAllData"],operation_summary="get all data using invitation code",manual_parameters=[invitationCode])
    def get(self, request):
        
        invitation_code = request.query_params.get('invitationCode', None)
        if not invitation_code:
            return Response({"Status": False, "message": "Invitation does not exists !"}, status=HTTP_200_OK)
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        query_check_profile_id_exists = ProfileTable.objects.filter(Q(bride_invitation_code=invitation_code) |
                                                                        Q(groom_invitation_code=invitation_code))
        if query_check_profile_id_exists:
            get_userid_invitationcode=ProfileTable.objects.get(Q(bride_invitation_code=invitation_code) | Q(groom_invitation_code=invitation_code)).id_id
        
            if str(get_token_to_id)==str(get_userid_invitationcode):
                query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
                
                query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
                
                if str(invitation_code)==str(query_groom_code_check):
                    query_check_profile_id = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
                    get_profile = ProfileTable.objects.get(pk=query_check_profile_id)
                    
                    #############################################################event###################################
                    query_get_user = UserTable.objects.get(id=get_token_to_id)
                    get_album = AlbumTable.objects.filter(profile_id=get_profile.profile_id).values('album_id', 'name', 
                                                                                                    'cover_image', 'profile_id')
                
                    add_album_data = []

                    get_album = AlbumTable.objects.filter(profile_id_id=query_check_profile_id).values('album_id', 'name', 
                                                                                                'cover_image', 'profile_id')
                    for i in get_album:
                        get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id')
                        i.__setitem__('AlbumMedia', get_albumMedia)
                        add_album_data.append(i)
                    return Response({"Status": True, "message": "Fetch all Data successfully.",
                                    "isAdmin":True,
                                    "profile": {
                                        "profile_id": get_profile.profile_id,
                                        "bride_name": get_profile.bride_name,
                                        "bride_image": str(get_profile.bride_image),
                                        "groom_name": get_profile.groom_name,
                                        "groom_image": str(get_profile.groom_image),
                                        "wedding_date": get_profile.wedding_date,
                                        "isBride":get_profile.isBride,
                                        "bride_invitation_code": query_bride_code_check,
                                        "groom_invitation_code": query_groom_code_check,
                                        "bride_invitation_link": get_profile.bride_invitation_link,
                                        "groom_invitation_link": get_profile.groom_invitation_link,
                                        "id": query_get_user.id,
                                        "phonenumber": query_get_user.phonenumber,
                                        "countrycode":query_get_user.countrycode,
                                        "user_email": query_get_user.email,
                                    },
                                    "home":{"invitation_message":get_profile.invitation_message,
                                            "images":get_profile.images,
                                            "wedding_date":get_profile.wedding_date},
                                    "about": About_data(request),
                                    "album":  Album_data(request),
                                    "contacts": Contact_Data_invitationcode(request,invitation_code),
                                    "events": Event_Data_invitationcode(request,invitation_code),
                                    }, status=HTTP_200_OK)

                    
                elif str(invitation_code)==str(query_bride_code_check):
                    query_check_profile_id = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
                    get_profile = ProfileTable.objects.get(pk=query_check_profile_id)
                    query_get_user = UserTable.objects.get(id=get_token_to_id)
                    get_album = AlbumTable.objects.filter(profile_id=get_profile.profile_id).values('album_id', 'name', 
                                                                                                    'cover_image', 'profile_id')
                    
                    add_album_data = []
                    get_album = AlbumTable.objects.filter(profile_id=query_check_profile_id).values('album_id', 'name', 
                                                                                                'cover_image', 'profile_id')
                                                                    
                    for i in get_album:
                        get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id')
                        i.__setitem__('AlbumMedia', get_albumMedia)
                        add_album_data.append(i)
                    return Response({"Status": True, "message": "Fetch all Data successfully.",
                                    "isAdmin":True,
                                    "profile": {
                                        "profile_id": get_profile.profile_id,
                                        "bride_name": get_profile.bride_name,
                                        "bride_image": str(get_profile.bride_image),
                                        "groom_name": get_profile.groom_name,
                                        "groom_image": str(get_profile.groom_image),
                                        "wedding_date": get_profile.wedding_date,
                                        "isBride":get_profile.isBride,
                                        "bride_invitation_code": get_profile.bride_invitation_code,
                                        "groom_invitation_code": get_profile.groom_invitation_code,
                                        "bride_invitation_link": get_profile.bride_invitation_link,
                                        "groom_invitation_link": get_profile.groom_invitation_link,
                                        "id": query_get_user.id,
                                        "phonenumber": query_get_user.phonenumber,
                                        "countrycode":query_get_user.countrycode,
                                        "user_email": query_get_user.email,
                                    },
                                    "home":{"invitation_message":get_profile.invitation_message,
                                            "images":get_profile.images,
                                            "wedding_date":get_profile.wedding_date},
                                    "about": About_data(request),
                                    "album": Album_data(request),
                                    "contacts":  Contact_Data_invitationcode(request,invitation_code),
                                    "events": Event_Data_invitationcode(request,invitation_code),
                                    }, status=HTTP_200_OK)
            else:
                query_check_profile_id_exists = ProfileTable.objects.filter(Q(bride_invitation_code=invitation_code) |
                                                                            Q(groom_invitation_code=invitation_code))
                if  query_check_profile_id_exists:
                    query_check_profile_id = ProfileTable.objects.get(Q(bride_invitation_code=invitation_code) |
                                                                                Q(groom_invitation_code=invitation_code)).profile_id
                    get_profile = ProfileTable.objects.get(pk=query_check_profile_id)
                    ######################################################## about #################################
                    get_about = AboutTable.objects.filter(profile_id_id=query_check_profile_id).values('about_id','profile_id',  'title', 'story_type',
                        'image', 'description', 'date_of_birth', 'hobbies', 'occupation')

                    groom_data=[]
                    bride_data={}
                    ourstory_data={}
                    for i in get_about:
                        if str(i['story_type'])==str("groom"):
                            get_groom=AboutTable.objects.filter(Q(profile_id_id=get_profile.profile_id) and Q(story_type="groom")).values('about_id','profile_id','title',
                                                                                                                            'image',
                                                                                                                            'description',
                                                                                                                            'story_type',
                                                                                                                            'date_of_birth',
                                                                                                                            'occupation',
                                                                                                                            'hobbies')
                            groom_data.append(i)
                        if str(i['story_type'])==str("bride"):
                            get_groom=AboutTable.objects.filter(Q(profile_id_id=get_profile.profile_id) and Q(story_type="bride")).values('about_id','profile_id','title',
                                                                                                                            'image',
                                                                                                                            'description',
                                                                                                                            'story_type',
                                                                                                                            'date_of_birth',
                                                                                                                            'occupation',
                                                                                                                            'hobbies')
                            bride_data.update(i)
                        if str(i['story_type'])==str("ourstory"):
                            get_groom=AboutTable.objects.filter(Q(profile_id_id=get_profile.profile_id) and Q(story_type="ourstory")).values('about_id','profile_id','title',
                                                                                                                            'image',
                                                                                                                            'description',
                                                                                                                            'story_type',
                                                                                                                            'date_of_birth',
                                                                                                                            'occupation',
                                                                                                                            'hobbies')
                            ourstory_data.update(i)
                    groom_data.append(bride_data)
                    groom_data.append(ourstory_data)
                    
                    ###############################################about
                    get_contact = ContactTable.objects.filter(invitation_code=invitation_code).values(
                                    'contact_id', 'name', 'phonenumber','countrycode', 'image', 'comment', 'invitation_code').order_by('-created_at')
                    
                    ####################################################event###########################################
                    add_event_startdate=[]

                    get_event=EventTable.objects.filter(invitation_code=invitation_code).values('event_id', 'invitation_code',
                                                                                                    'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                                    'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
                    for i in get_event:
                        event_start_date=Event_start_date(i["event_start_date"])
                        get_event_query = EventTable.objects.filter(invitation_code=i['invitation_code']).values('event_id', 'invitation_code',
                                                                                                    'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                                    'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
                        i.__setitem__('event_start_date', event_start_date)
                        add_event_startdate.append(i)
                    add_event=[]
                    for i in add_event_startdate:
                        event_end_date=Event_start_date(i["event_end_date"])
                        get_event_query = EventTable.objects.filter(invitation_code=i['invitation_code']).values('event_id', 'invitation_code',
                                                                                                    'event_name', 'event_image', 'event_address','event_start_date', 'event_end_date',
                                                                                                    'event_host_name', 'event_host_image', 'event_latitude', 'event_longitude').order_by('-created_at')
                        i.__setitem__('event_end_date', event_end_date)
                        add_event.append(i)
                    #############################################################event###################################
                    query_get_user=ProfileTable.objects.get(Q(bride_invitation_code=invitation_code) |
                                                                                Q(groom_invitation_code=invitation_code)).id
                    get_home = ProfileTable.objects.filter(profile_id=query_check_profile_id).values('invitation_message', 'images')
                    
                    add_album_data = []
                    get_album = AlbumTable.objects.filter(profile_id=query_check_profile_id).values('album_id', 'name', 
                                                                                                'cover_image', 'profile_id').order_by('-created_at')
                                                                    
                    for i in get_album:
                        get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id').order_by('-created_at')
                        i.__setitem__('AlbumMedia', get_albumMedia)
                        add_album_data.append(i)
                    return Response({"Status": True, "message": "Fetch all Data successfully.",
                                    "isAdmin":False,
                                    "profile": {
                                        "profile_id": get_profile.profile_id,
                                        "bride_name": get_profile.bride_name,
                                        "bride_image": str(get_profile.bride_image),
                                        "groom_name": get_profile.groom_name,
                                        "groom_image": str(get_profile.groom_image),
                                        "wedding_date": get_profile.wedding_date,
                                        "isBride":get_profile.isBride,
                                        "bride_invitation_code": get_profile.bride_invitation_code,
                                        "groom_invitation_code": get_profile.groom_invitation_code,
                                        "bride_invitation_link": get_profile.bride_invitation_link,
                                        "groom_invitation_link": get_profile.groom_invitation_link,
                                        "id": query_get_user.id,
                                        "phonenumber": query_get_user.phonenumber,
                                        "countrycode":query_get_user.countrycode,
                                        "user_email": query_get_user.email,
                                    },
                                    "home":{"invitation_message":get_profile.invitation_message,
                                            "images":get_profile.images,
                                            "wedding_date":get_profile.wedding_date},
                                    "about": groom_data,
                                    "album": add_album_data,
                                    "contacts": get_contact,
                                    "events": add_event,
                                    }, status=HTTP_200_OK)
                else :
                    return Response({"Status": False, "message": "Invitation does not exists !"}, status=HTTP_200_OK)
        else :
            return Response({"Status": False, "message": "Invitation does not exists !"}, status=HTTP_200_OK)

def indexPage(request):
    return render(request, "index.html")

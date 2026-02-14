from .import_view import *
###################################################################### Add API for Album ######################################################################
class Album(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=AlbumSerializer
   
    def post(self, request):
        profile_id = request.data.get('profile_id', None)
        name = request.data.get('name', None)
        cover_image = request.data.get('cover_image', None)
        size = 12
        chars = string.digits + string.ascii_lowercase 
        album_id ="album" + ''.join(random.choice(chars) for _ in range(size))
        if not profile_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if not name:
            return Response({"Status": False, "message": "Please, Enter album name."}, status=HTTP_200_OK)
        if not cover_image:
            return Response({"Status": False, "message": "Please, Select cover image."}, status=HTTP_200_OK)

        if cover_image == "":
            return Response({"Status": False, "message": "Please, Select valid image"}, status=HTTP_200_OK)
        if len(name)>512:
            return Response({"Status": False, "message": "Please Enter valid value"}, status=HTTP_200_OK)
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        #########Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############
       
        if str(get_profile.profile_id ) == str(profile_id):
            image_path = cover_image.split('/')
            for i in range(len(image_path)):
                final_image = image_path[-1]
                check_id = image_path[-1]
            check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
            if not str(check_id) in str(get_token_to_id):
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
            if str(final_image) in str(check_image):
                query_create_album_data = AlbumTable.objects.create(album_id=album_id,profile_id_id=profile_id,
                                                                    name=name, cover_image=cover_image)
                
                get_all_data=AlbumTable.objects.filter(cover_image=cover_image).values('album_id','profile_id','name','cover_image')
                
                return Response({"Status": True, "message": "Album Created Successfully","isAdmin":True,"album":Album_data(request),
                                                                                                        "profile": {"profile_id": get_profile.profile_id,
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
                                                                                                            "user_email": query_get_user.email
                                                                                                            },
                                                                                                        "home":{"invitation_message":get_profile.invitation_message,
                                                                                                                "images":get_profile.images,
                                                                                                                "wedding_date":get_profile.wedding_date},
                                                                                                        "about": About_data(request),
                                                                                                    "contacts": ContactData(request),
                                                                                                    "events": EventData(request)}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
###################################################################### Update API for Album ######################################################################
class UpdateAlbum(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=UpdateAlbumSerializer
    
   
    def put(self, request):
        profile_id = request.data.get('profile_id', None)
        name = request.data.get('name', None)
        cover_image = request.data.get('cover_image', None)
        album_id = request.data.get('album_id', None)
        if not profile_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if not album_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if cover_image == "":
            return Response({"Status": False, "message": "Please, Select valid image"}, status=HTTP_200_OK)
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        ######### Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############
        
        if str(get_profile.profile_id ) == str(profile_id):
            if album_id:
                query_check_album_id = AlbumTable.objects.filter(pk=album_id)
                if not query_check_album_id:
                    return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
                if name:
                    if len(name)>512:
                        return Response({"Status": False, "message": "Please Enter valid value"}, status=HTTP_200_OK)
                    query_update_cover_image = AlbumTable.objects.filter(pk=album_id).update(profile_id_id=profile_id,name=name)
                if cover_image:
                    image_path = cover_image.split('/')
                    for i in range(len(image_path)):
                        final_image = image_path[-1]
                        check_id = image_path[-1]
                    check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                    if not str(check_id) in str(get_token_to_id):
                        return Response({"Status": False, "message": "Image is not valid."}, status=HTTP_200_OK)
                    if str(final_image) in str(check_image):
                        album_cover_image = AlbumTable.objects.get(pk=album_id).cover_image
                        if str(album_cover_image)==str(cover_image):
                            query_update_cover_image = AlbumTable.objects.filter(pk=album_id).update(profile_id_id=profile_id,cover_image=cover_image)
                        else :   
                            full_album_image_path = str(settings.BASE_DIR) + '/' + album_cover_image
                            if os.path.exists(full_album_image_path):
                                os.remove(full_album_image_path)
                            else:
                                pass
                            query_update_cover_image = AlbumTable.objects.filter(pk=album_id).update(profile_id_id=profile_id,cover_image=cover_image)
                    else:
                        return Response({"Status": False, "message": "Image path is not valid."}, status=HTTP_200_OK)
                return Response({"Status": True, "message": "Album updated successfully","isAdmin":True,"album":Album_data(request),
                                                                                               "profile": {"profile_id": get_profile.profile_id,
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
                                                                                                        "cou     ntrycode":query_get_user.countrycode,
                                                                                                        "user_email": query_get_user.email
                                                                                                        },
                                                                                                    "home":{"invitation_message":get_profile.invitation_message,
                                                                                                            "images":get_profile.images,
                                                                                                            "wedding_date":get_profile.wedding_date},
                                                                                                    "about": About_data(request),
                                                                                                    "contacts": ContactData(request),
                                                                                                    "events": EventData(request)}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
###################################################################### get API for Album ######################################################################
class Album_profile_id(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    profile_id=openapi.Parameter('profile_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    album_id=openapi.Parameter('album_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    
    def get(self, request, ):
        profile_id = request.query_params.get('profile_id', None)
        album_id = request.query_params.get('album_id', None)

        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
        ######### Check token id and invitation id is match or not #############
        if profile_id:
            if str(get_profile)==str(profile_id):
                query_check_profile_id = ProfileTable.objects.filter(pk=profile_id).exists()
                if query_check_profile_id:
                    album_data = []
                    get_album = AlbumTable.objects.filter(profile_id=profile_id).values('album_id', 'name', 'cover_image', 'profile_id').order_by('-created_at')
                    for i in get_album:
                        get_albumMedia = AlbumMediaTable.objects.filter(album_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id').order_by('-created_at')[:4]
                        i.__setitem__('AlbumMedia', get_albumMedia)
                        album_data.append(i)
                        
                    return Response({"Status": True, "message": "Fetch data successfully", "Album": get_album},status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message" :"Profile does not exists","Baseurl": Baseurl,}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message" :"Profile does not exists","Baseurl": Baseurl,}, status=HTTP_200_OK)
        elif album_id:
            query_check_about_id = AlbumTable.objects.filter(pk=album_id).exists()
            if query_check_about_id:
                get_profileid=AlbumTable.objects.get(pk=album_id).profile_id_id
                query_check_profile_id_token = ProfileTable.objects.get(pk=get_profileid).profile_id
                query_album_id_check = AlbumTable.objects.filter(profile_id_id=query_check_profile_id_token).values('album_id')          
                albumdata = []
                for element in query_album_id_check:
                    list_id = element['album_id']
                    if list_id not in albumdata:
                        albumdata.append(list_id)
                album_lst = albumdata 
                query_album=AlbumTable.objects.filter(album_id=album_id).album_id__in=album_lst
                if album_id in query_album:
                    query_check_album_id = AlbumTable.objects.filter(pk=album_id).exists()
                    
                    if query_check_album_id:
                        album_data = []
                        get_album = AlbumTable.objects.filter(album_id=album_id).values('album_id', 'name', 'cover_image', 'profile_id').order_by('-created_at')
                        for i in get_album:
                            get_albumMedia = AlbumMediaTable.objects.filter(album_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id').order_by('-created_at')[:4]
                            i.__setitem__('AlbumMedia', get_albumMedia)
                            album_data.append(i)
                            
                        return Response({"Status": True, "message": "Fetch data successfully","Album": get_album},status=HTTP_200_OK)
                    else:
                        return Response({"Status": False, "message" :"Album does not exists","Baseurl": Baseurl,}, status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        else :
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
###################################################################### delete API for Album ######################################################################
class DeleteAlbumAPI(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated, ])
    album_id=openapi.Parameter('album_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    @swagger_auto_schema(tags=["Album"],operation_summary="delete album media using id",manual_parameters=[album_id])
    def delete(self,request, ):
        album_id = request.query_params.get('album_id', None)
         
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        ######### Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############
        ########## check album id ##############
        query_album_id_check = AlbumTable.objects.filter(profile_id_id=get_profile.profile_id ).values('album_id')          
        data = []
        for element in query_album_id_check:
            list_id = element['album_id']
            if list_id not in data:
                data.append(list_id)
        new_lst = data 
        query_album=AlbumTable.objects.filter(album_id=album_id).album_id__in=new_lst
        ########## end check album id ##############

        if album_id in query_album:
            query_check_album_id = AlbumTable.objects.filter(album_id=album_id).exists()
            if query_check_album_id:
                query_delete_album = AlbumTable.objects.filter(album_id=album_id).delete()
                return Response({"Status": True, "message": "Album deleted successfully.","isAdmin":True,"album":Album_data(request),
                                                                                               "profile": {"profile_id": get_profile.profile_id,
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
                                                                                                        "user_email": query_get_user.email
                                                                                                        },
                                                                                                    "home":{"invitation_message":get_profile.invitation_message,
                                                                                                            "images":get_profile.images,
                                                                                                            "wedding_date":get_profile.wedding_date},
                                                                                                    "about": About_data(request),
                                                                                                    "contacts": ContactData(request),
                                                                                                    "events": EventData(request)}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message": "Album does not exists."}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
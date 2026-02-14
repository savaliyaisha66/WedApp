from .import_view import *

###################################################################### Add API for AlbumMedia ######################################################################
class AlbumMediaAdd(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=AlbumMediaSerializer
    
   
    def post(self, request):
         
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        #####################################################
        album_id = request.data.get('album_id', None)
        album_images = request.data.get('album_images', None)
        # media_type = request.data.get('media_type', None)
        if not album_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if not album_images:
            return Response({"Status": False, "message": "Please, Select album images."}, status=HTTP_200_OK)
        if album_images == "":
            return Response({"Status": False, "message": "Please, Select valid image"}, status=HTTP_200_OK)
        query_check_album_id = AlbumTable.objects.filter(album_id=album_id).values('album_id')
        
        if not query_check_album_id:
            return Response({"Status": False, "message": "Album does not exists."}, status=HTTP_200_OK)

        for album_images in album_images:

            image_path = album_images['path']
            media_type = album_images['type']

            size = 12
            chars = string.digits + string.ascii_lowercase 
            albumMedia_id ="albumMedia" + ''.join(random.choice(chars) for _ in range(size)) 

            if not media_type == "image" or media_type == "video":
                return Response({"Status": False, "message": "Please, Enter valid media/image."}, status=HTTP_200_OK)

            if 'id' not in album_images:
                id = 0
            else:
                id = album_images['id']

            final_path = image_path.split('/')
            for i in range(len(final_path)):
                final_image = final_path[-1]
                check_id = final_path[-1]
            check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
            if not str(check_id) in str(get_token_to_id):
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
            if not str(final_image) in str(check_image):
                return Response({"Status": False, "message": "Image Path is not Valid."}, status=HTTP_200_OK)

            # if id == 0:
            query_create_albumMedia = AlbumMediaTable.objects.create(albumMedia_id=albumMedia_id,album_id_id=album_id, album_images=image_path,
                                                                        media_type=media_type)
            get_all_data=AlbumMediaTable.objects.filter(album_id=album_id).values('albumMedia_id','album_id','album_images','media_type')

            ######### Return response data ##############
            query_check_profile_id= ProfileTable.objects.get(id_id=get_token_to_id).profile_id
            get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
            query_get_user = UserTable.objects.get(id=get_token_to_id)

        return Response({"Status": True, "message": "Album created successfully.","isAdmin":True,"albumMedia":get_all_data,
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
                                                                                                "about":About_data(request),
                                                                                                "contacts":ContactData(request),
                                                                                                "events": EventData(request),
                                                                                                "album":Album_data(request)}, status=HTTP_200_OK)
###################################################################### Update API for AlbumMedia ######################################################################
class UpdateAlbumMedia(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=UpdateAlbumMediaSerializer
    
   
    def put(self, request):
            
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        #####################################################
        album_id = request.data.get('album_id', None)
        albumMedia_id=request.data.get('albumMedia_id',None)
        album_images = request.data.get('album_images', None)
        

        if not album_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if not album_images:
            return Response({"Status": False, "message": "Please, Select album images."}, status=HTTP_200_OK)

        if not albumMedia_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)

        if album_images == "":
            return Response({"Status": False, "message": "Please, Select valid image"}, status=HTTP_200_OK)

        query_check_album_id = AlbumTable.objects.filter(album_id=album_id).values('album_id')
        if not query_check_album_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)

        for file in album_images:
            image_path = file['path']
            media_type = file['type']

            if not media_type == "image" or media_type == "video":
                return Response({"Status": False, "message": "Please, Select valid media/image."}, status=HTTP_200_OK)
            final_path = image_path.split('/')
            for i in range(len(final_path)):
                final_image = final_path[-1]
                check_id = final_path[-1]
            check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
            if not str(check_id) in str(get_token_to_id):
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
            if not str(final_image) in str(check_image):
                return Response({"Status": False, "message": "Image Path is not Valid."}, status=HTTP_200_OK)
            query_check_album_media_id = AlbumMediaTable.objects.filter(pk=albumMedia_id)
            if not query_check_album_media_id:
                return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
            albumMedia_images = AlbumMediaTable.objects.get(pk=albumMedia_id).album_images
            if str(albumMedia_images)==str(image_path):
                query_update_albumMedia = AlbumMediaTable.objects.filter(pk=albumMedia_id).update(album_id_id=album_id,
                                                                                    album_images=image_path,
                                                                                    media_type=media_type)
            else:
                full_albumMedia_image_path = str(settings.BASE_DIR) + '/' + albumMedia_images
                if os.path.exists(full_albumMedia_image_path):
                    os.remove(full_albumMedia_image_path)
                else:
                    pass
                query_update_albumMedia = AlbumMediaTable.objects.filter(pk=albumMedia_id).update(album_id_id=album_id,
                                                                                    album_images=image_path,
                                                                                    media_type=media_type)
           ######### Return response data ##############
            get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
            query_get_user = UserTable.objects.get(id=get_token_to_id)
            
            ######### Return response data ##############
            return Response({"Status": True,"message": "Album updated successfully.","isAdmin":True,"album":Album_data(request),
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
                                                                                            "about":About_data(request),
                                                                                            "contacts":ContactData(request),
                                                                                            "events": EventData(request),
                                                                                                
                                                                                            }, status=HTTP_200_OK)
        # return Response({"Status": True, "message": "Album created successfully."}, status=HTTP_200_OK)
###################################################################### get API for AlbumMedia ######################################################################
class Check_album_media_exists(generics.GenericAPIView):
    permission_classes=[permissions.AllowAny, ]
    album_id=openapi.Parameter('album_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    albumMedia_id=openapi.Parameter('albumMedia_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    
    def get(self, request, ):
        check_album_id = request.query_params.get('album_id', None)
        check_albumMedia_id = request.query_params.get('albumMedia_id', None)
        ######### Check token id and invitation id is match or not ##############
        if check_album_id:
            query_check_about = AlbumTable.objects.filter(pk=check_album_id).exists()
            if query_check_about:
                get_profileid=AlbumTable.objects.get(pk=check_album_id).profile_id_id
                query_album_id_check = AlbumTable.objects.filter(profile_id_id=get_profileid).values('album_id')          
                data = []
                for element in query_album_id_check:
                    list_id = element['album_id']
                    if list_id not in data:
                        data.append(list_id)
                new_lst = data 
                query_album=AlbumTable.objects.filter(album_id=check_album_id).album_id__in=new_lst
                if check_album_id in query_album:
                    query_check_album_id = AlbumTable.objects.filter(pk=check_album_id).exists()
                    if query_check_album_id:
                        query_album_media = AlbumMediaTable.objects.filter(album_id_id=check_album_id).values('albumMedia_id', 'album_id', 'album_images',
                                                                                                            'media_type')
                        return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Albummedia": query_album_media},
                                            status=HTTP_200_OK)
                    else:
                        return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        elif check_albumMedia_id:
            query_check_aboutmedia = AlbumMediaTable.objects.filter(pk=check_albumMedia_id).exists()
            if query_check_aboutmedia:
                get_albumid=AlbumMediaTable.objects.get(pk=check_albumMedia_id).album_id_id
                get_profileid=AlbumTable.objects.get(pk=get_albumid).profile_id_id
                query_check_profile_id_token = ProfileTable.objects.get(pk=get_profileid).profile_id
                query_album_id_check = AlbumTable.objects.filter(profile_id_id=query_check_profile_id_token).values('album_id') 
                albumdata = []
                for element in query_album_id_check:
                    list_id = element['album_id']
                    if list_id not in albumdata:
                        albumdata.append(list_id)
                album_lst = albumdata 
            
                query_albumMedia_id=AlbumMediaTable.objects.filter(album_id_id__in=album_lst).values('albumMedia_id')
                albumMediadata = []
                for element in query_albumMedia_id:
                    list_id = element['albumMedia_id']
                    if list_id not in albumMediadata:
                        albumMediadata.append(list_id)
                albumMedia_lst = albumMediadata  
                query_albumMedia=AlbumMediaTable.objects.filter(albumMedia_id=check_albumMedia_id).albumMedia_id__in=albumMedia_lst
            
                if check_albumMedia_id in query_albumMedia:
                    query_check_albumMedia_id = AlbumMediaTable.objects.filter(pk=check_albumMedia_id).exists()
                    
                    if query_check_albumMedia_id:
                        query_album_media = AlbumMediaTable.objects.filter(pk=check_albumMedia_id).values('albumMedia_id', 'album_id', 'album_images',
                                                                                                            'media_type')
                        return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Albummedia": query_album_media},
                                            status=HTTP_200_OK)
                    else:
                        return Response({"Status": False, "message" :"Album Media does not exists"}, status=HTTP_200_OK)
                else:
                        return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
###################################################################### delete API for Album ######################################################################
class DeleteAlbumMediaAPI(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated, ])
    albumMedia_id=openapi.Parameter('albumMedia_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    
    def delete(self,request, ):
        albumMedia_id = request.query_params.get('albumMedia_id', None)
         
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        ######### Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############
        query_check_album_id = AlbumMediaTable.objects.filter(albumMedia_id=albumMedia_id).exists()
        if query_check_album_id:
            query_delete_album = AlbumMediaTable.objects.filter(albumMedia_id=albumMedia_id).delete()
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
            return Response({"Status": False, "message": "Album Media does not exists."}, status=HTTP_200_OK)
        
###################################################################### Delete API for AlbumMedia ######################################################################
class DeleteImages(generics.GenericAPIView):   
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=DeleteAlbumMediaSerializers
    
    # @swagger_auto_schema(
    #     tags=["AlbumMedia"],
    #     operation_summary="delete media using media path",
    #     request_body=openapi.Schema(
    #         type=openapi.TYPE_OBJECT,
    #         required=['media_path_array'],
    #         properties={
    #             'media_path_array': openapi.Schema(type=openapi.TYPE_STRING)
    #         },
    #     ),
    # )
    
    def delete(self,request,):
        media_path_array = request.data.get('media_path_array', None)

        if not media_path_array:
            return Response({"Status": False, "message": "Please, Enter media"}, status=HTTP_200_OK)

        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
       
        for k in range(len(media_path_array)):
            final = media_path_array[k]
            image_path = final.split('/')
            final_check_id = image_path[1]
            
            if not str(get_token_to_id) in str(final_check_id):
                return Response({"Status": False, "message": "You don't have Access to delete images."}, status=HTTP_403_FORBIDDEN)
            check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
            final_path = image_path[2]
            if not final_path in check_image:
                return Response({"Status": False, "message": "File not found"}, status=HTTP_200_OK)
            os.remove(os.path.join(settings.MEDIA_ROOT + final[5:]))
        return Response({"Status": True, "message": "File deleted successfully", "data": {"path": media_path_array, }}, status=HTTP_200_OK)


from .import_view import *
###################################################################### Add API for Profile ######################################################################
class User_Profile(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=ProfileSerializer
    def post(self, request):
        size = 12 
        chars = string.ascii_lowercase + string.digits
        bride_code_generate = ''.join(random.choice(chars) for _ in range(size))
        groom_code_generate = ''.join(random.choice(chars) for _ in range(size))
        bride_Invitation_link = "https://weddinginvitation.page.link?invitation_code=" + bride_code_generate
        groom_Invitation_link = "https://weddinginvitation.page.link?invitation_code=" + groom_code_generate
        bride_name = request.data.get('bride_name', None)
        bride_image = request.data.get('bride_image', None)  # media/30/image6.png
        groom_name = request.data.get('groom_name', None)
        groom_image = request.data.get('groom_image', None)  # media/30/image3.png
        wedding_date = request.data.get('wedding_date', None)
        isBride=request.data.get('isBride',None)

        size = 8

        chars = string.digits + string.ascii_lowercase 
        profile_id ="profile" + ''.join(random.choice(chars) for _ in range(size))
        ################### Header Token to get ID of User ###################
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        check_profile_add=ProfileTable.objects.filter(id=get_token_to_id)
        ##################################################
             
        if not check_profile_add.exists():
            query_check_user_id = ProfileTable.objects.filter(id=get_token_to_id)
            query_get_user_id = UserTable.objects.get(pk=get_token_to_id)
            query_create_details = ProfileTable.objects.filter(id=get_token_to_id).create(profile_id=profile_id,
                                                                                            bride_name=bride_name,
                                                                                            bride_image=bride_image,
                                                                                            groom_name=groom_name,
                                                                                            groom_image=groom_image,
                                                                                            wedding_date=wedding_date,
                                                                                            isBride=isBride,
                                                                                            bride_invitation_code=bride_code_generate,
                                                                                            groom_invitation_code=groom_code_generate,
                                                                                            bride_invitation_link=bride_Invitation_link,
                                                                                            groom_invitation_link=groom_Invitation_link,
                                                                                            id=query_get_user_id, )
            return Response({"Status": True, "message": "Profile Created"})
        else:    
            query_check_name_email = UserTable.objects.exclude(firstName__exact='').exclude(email__exact='').filter(id=get_token_to_id)
            if query_check_name_email:
                query_get_user = UserTable.objects.get(id=get_token_to_id)
                query_get_user_profile = ProfileTable.objects.get(id=get_token_to_id)
                return Response({"Status": True, "message": "Welcome, Back {0} {1}.".format(query_get_user.firstName, query_get_user.lastName),
                                    "isUserRegistered": True,
                                    "isProfileComplete": True,
                                    "profile": {
                                        "profile_id": query_get_user_profile.profile_id,
                                        "bride_name": query_get_user_profile.bride_name,
                                        "bride_image": str(query_get_user_profile.bride_image),
                                        "groom_name": query_get_user_profile.groom_name,
                                        "groom_image": str(query_get_user_profile.groom_image),
                                        "wedding_date": query_get_user_profile.wedding_date,
                                        "isBride":query_get_user_profile.isBride,
                                        "bride_invitation_code": query_get_user_profile.bride_invitation_code,
                                        "groom_invitation_code": query_get_user_profile.groom_invitation_code,
                                        "bride_invitation_link": query_get_user_profile.bride_invitation_link,
                                        "groom_invitation_link": query_get_user_profile.groom_invitation_link,
                                        "id": query_get_user.id,
                                        "phonenumber": query_get_user.phonenumber,
                                        "countrycode":query_get_user.countrycode,
                                        "user_email": query_get_user.email,
                                    }
                                }, status=HTTP_200_OK)
            else:
                query_get_user = UserTable.objects.get(id=get_token_to_id)
                query_get_user_profile = ProfileTable.objects.get(id=get_token_to_id)
                return Response({"Status": True, "message": "Welcome, Back {0} {1}".format(query_get_user.firstName, query_get_user.lastName),
                                    "isUserRegistered": False,
                                    "isProfileComplete": True,
                                    "profile": {
                                        "profile_id": query_get_user_profile.profile_id,
                                        "bride_name": query_get_user_profile.bride_name,
                                        "bride_image": str(query_get_user_profile.bride_image),
                                        "groom_name": query_get_user_profile.groom_name,
                                        "groom_image": str(query_get_user_profile.groom_image),
                                        "wedding_date": query_get_user_profile.wedding_date,
                                        "isBride":query_get_user_profile.isBride,
                                        "bride_invitation_code": query_get_user_profile.bride_invitation_code,
                                        "groom_invitation_code": query_get_user_profile.groom_invitation_code,
                                        "bride_invitation_link": query_get_user_profile.bride_invitation_link,
                                        "groom_invitation_link": query_get_user_profile.groom_invitation_link,
                                        "id": query_get_user.id,
                                        "phonenumber": query_get_user.phonenumber,
                                        "countrycode":query_get_user.countrycode,
                                        "user_email": query_get_user.email,
                                    }
                                }, status=HTTP_200_OK)
        # else:
            # return Response({"Status": False, "message": "Profile already exists."}, status=HTTP_200_OK)
###################################################################### Update API for Profile ######################################################################
class UpdateUserProfile(generics.GenericAPIView):    
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=UpdateProfileSerializer
    def put(self, request):
        bride_name = request.data.get('bride_name', None)
        bride_image = request.data.get('bride_image', None)  # media/30/image6.png
        groom_name = request.data.get('groom_name', None)
        groom_image = request.data.get('groom_image', None)  # media/30/image3.png
        wedding_date = request.data.get('wedding_date', None)
        profile_id = request.data.get('profile_id')
        isBride=request.data.get('isBride',None)
        ################### Header Token to get ID of User ###################
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        get_profile_id=ProfileTable.objects.get(id_id=get_token_to_id).profile_id
        ##################################################
        
        if groom_image == "":
            return Response({"Status": False, "message": "Please, select valid image"}, status=HTTP_200_OK)
        if bride_image == "":
            return Response({"Status": False, "message": "Please, select valid image"}, status=HTTP_200_OK)
        
        query_get_user_id = UserTable.objects.get(id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        
        if str(profile_id)==str(get_profile_id):            
            if bride_name:
                if len(bride_name)>254:
                    return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
                query_bridename_update=ProfileTable.objects.filter(id=get_token_to_id).update(bride_name=bride_name)
                query_aboutbrideupdate=AboutTable.objects.filter(Q(profile_id_id=profile_id) and Q(story_type="bride")).update(title=bride_name)             
            if bride_image:
                # final_path = bride_image.split('/')
                # for i in range(len(final_path)):
                #     final_image = final_path[2]
                #     check_id = final_path[1]
                # check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                
                # if not str(check_id) in str(get_token_to_id):
                #     return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                # if not str(final_image) in str(check_image):
                #     return Response({"Status": False, "message": "Image Path is not valid"}, status=HTTP_200_OK)
                query_aboutbrideimageupdate=AboutTable.objects.filter(Q(profile_id_id=profile_id) and Q(story_type="bride")).update(image=bride_image)             
                query_brideimage_update=ProfileTable.objects.filter(id=get_token_to_id).update(bride_image=bride_image)
            if groom_name:
                if len(groom_name)>254:
                    return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
                query_groomname_update=ProfileTable.objects.filter(id=get_token_to_id).update(groom_name=groom_name)
                query_aboutgroomupdate=AboutTable.objects.filter(Q(profile_id_id=profile_id) and Q(story_type="groom")).update(title=groom_name)             
            if groom_image:
                # final_path = groom_image.split('/')
                # for i in range(len(final_path)):
                #     final_image = final_path[2]
                #     check_id = final_path[1]
                # check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                # print("This is check Image => ", check_image)
                # if not str(check_id) in str(get_token_to_id):
                    
                #     return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                # if not str(final_image) in str(check_image):
                #     return Response({"Status": False, "message": "Image Path is not valid"}, status=HTTP_200_OK)
                query_aboutgroomimage_update=AboutTable.objects.filter(Q(profile_id_id=profile_id) and Q(story_type="groom")).update(image=groom_image)             
                query_groomimage_update=ProfileTable.objects.filter(id=get_token_to_id).update(groom_image=groom_image)  
            if wedding_date:
                query_weddingdate_update=ProfileTable.objects.filter(id=get_token_to_id).update(wedding_date=wedding_date)
            if isBride:
                query_isBride_update=ProfileTable.objects.filter(id=get_token_to_id).update(isBride=isBride)
            query_check_name_email = UserTable.objects.exclude(firstName__exact='').exclude(email__exact='').filter()

            if query_check_name_email:                                                                              
                query_get_user = UserTable.objects.get(id=get_token_to_id)
                query_get_user_profile = ProfileTable.objects.get(profile_id=profile_id)
                return Response({"Status": True, "message": "Welcome, Back {0} {1}".format(query_get_user.firstName, query_get_user.lastName),
                                    "isUserRegistered": True,
                                    "isProfileComplete": True,
                                    "isAdmin":True,
                                    "profile": {
                                        "profile_id": query_get_user_profile.profile_id,
                                        "bride_name": query_get_user_profile.bride_name,
                                        "bride_image": str(query_get_user_profile.bride_image),
                                        "groom_name": query_get_user_profile.groom_name,
                                        "groom_image": str(query_get_user_profile.groom_image),
                                        "wedding_date": query_get_user_profile.wedding_date,
                                        "isBride":query_get_user_profile.isBride,
                                        "bride_invitation_code": query_get_user_profile.bride_invitation_code,
                                        "groom_invitation_code": query_get_user_profile.groom_invitation_code,
                                        "bride_invitation_link": query_get_user_profile.bride_invitation_link,
                                        "groom_invitation_link": query_get_user_profile.groom_invitation_link,
                                        "id": query_get_user.id,
                                        "phonenumber": query_get_user.phonenumber,
                                        "countrycode":query_get_user.countrycode,
                                        "user_email": query_get_user.email,
                                    },
                                    "home":{"invitation_message":query_get_user_profile.invitation_message,
                                        "images":query_get_user_profile.images,
                                        "wedding_date":query_get_user_profile.wedding_date},
                                    "about": About_data(request),
                                    "album": Album_data(request),
                                    "contacts":  ContactData(request),
                                    "events": EventData(request),
                                    }, status=HTTP_200_OK)
            else:
                query_get_user = UserTable.objects.get(id=get_token_to_id)
                query_get_user_profile = ProfileTable.objects.get(id=get_token_to_id)
                return Response({"Status": True, "message": "Welcome, Back {0} {1}".format(query_get_user.firstName, query_get_user.lastName),
                                    "isUserRegistered": False,
                                    "isProfileComplete": True,
                                    "isAdmin":True,
                                    "profile": {
                                        "profile_id": query_get_user_profile.profile_id,
                                        "bride_name": query_get_user_profile.bride_name,
                                        "bride_image": str(query_get_user_profile.bride_image),
                                        "groom_name": query_get_user_profile.groom_name,
                                        "groom_image": str(query_get_user_profile.groom_image),
                                        "wedding_date": query_get_user_profile.wedding_date,
                                        "isBride":query_get_user_profile.isBride,
                                        "bride_invitation_code": query_get_user_profile.bride_invitation_code,
                                        "groom_invitation_code": query_get_user_profile.groom_invitation_code,
                                        "bride_invitation_link": query_get_user_profile.bride_invitation_link,
                                        "groom_invitation_link": query_get_user_profile.groom_invitation_link,
                                        "id": query_get_user.id,
                                        "phonenumber": query_get_user.phonenumber,
                                        "countrycode":query_get_user.countrycode,
                                        "user_email": query_get_user.email,
                                    },
                                    "home":{"invitation_message":query_get_user_profile.invitation_message,
                                        "images":query_get_user_profile.images,
                                        "wedding_date":query_get_user_profile.wedding_date},
                                    "about": About_data(request),
                                    "album": Album_data(request),
                                    "contacts":  ContactData(request),
                                    "events": EventData(request),
                                }, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)   
###################################################################### Get API for Profile ######################################################################      
class Profile_get(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    id=openapi.Parameter('id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    profile_id=openapi.Parameter('profile_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    def get(self, request, ):
        profile_id = request.query_params.get('profile_id', None)
        id = request.query_params.get('id', None)
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        get_profile_id=ProfileTable.objects.get(id_id=get_token_to_id).profile_id
        if id:
            if str(id)==str(get_token_to_id):
                query_check_user_id = ProfileTable.objects.filter(id=id).exists()
                if query_check_user_id:
                    get_profile = ProfileTable.objects.filter(profile_id=get_profile_id).values('profile_id', 'bride_name', 'bride_image', 'groom_name', 'wedding_date','isBride',
                                                                                            'bride_invitation_code', 'groom_invitation_code', 'bride_invitation_link', 'groom_invitation_link')
                    query_get_user = UserTable.objects.get(id=get_token_to_id)
                    query_get_user_profile = ProfileTable.objects.get(profile_id=get_profile_id)
                    return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl,
                                        "profile": {
                                            "profile_id": query_get_user_profile.profile_id,
                                            "bride_name": query_get_user_profile.bride_name,
                                            "bride_image": str(query_get_user_profile.bride_image),
                                            "groom_name": query_get_user_profile.groom_name,
                                            "groom_image": str(query_get_user_profile.groom_image),
                                            "wedding_date": query_get_user_profile.wedding_date,
                                            "isBride":query_get_user_profile.isBride,
                                            "bride_invitation_code": query_get_user_profile.bride_invitation_code,
                                            "groom_invitation_code": query_get_user_profile.groom_invitation_code,
                                            "bride_invitation_link": query_get_user_profile.bride_invitation_link,
                                            "groom_invitation_link": query_get_user_profile.groom_invitation_link,
                                            "id": query_get_user.id,
                                            "phonenumber": query_get_user.phonenumber,
                                            "countrycode":query_get_user.countrycode,
                                            "user_email": query_get_user.email,
                                        }},
                                        status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message" :"User does not exists"}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        elif profile_id:
            if str(profile_id)==str(get_profile_id):
                query_check_profile_id = ProfileTable.objects.filter(pk=profile_id).exists()
                
                if query_check_profile_id:
                    get_profile = ProfileTable.objects.filter(profile_id=profile_id).values('profile_id', 'bride_name', 'bride_image', 'groom_name', 'wedding_date','isBride',
                                                                                            'bride_invitation_code', 'groom_invitation_code', 'bride_invitation_link', 'groom_invitation_link')
                    query_get_user = UserTable.objects.get(id=get_token_to_id)
                    query_get_user_profile = ProfileTable.objects.get(profile_id=get_profile_id)
                    return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl,
                                        "profile": {
                                            "profile_id": query_get_user_profile.profile_id,
                                            "bride_name": query_get_user_profile.bride_name,
                                            "bride_image": str(query_get_user_profile.bride_image),
                                            "groom_name": query_get_user_profile.groom_name,
                                            "groom_image": str(query_get_user_profile.groom_image),
                                            "wedding_date": query_get_user_profile.wedding_date,
                                            "isBride":query_get_user_profile.isBride,
                                            "bride_invitation_code": query_get_user_profile.bride_invitation_code,
                                            "groom_invitation_code": query_get_user_profile.groom_invitation_code,
                                            "bride_invitation_link": query_get_user_profile.bride_invitation_link,
                                            "groom_invitation_link": query_get_user_profile.groom_invitation_link,
                                            "user_id": query_get_user.user_id,
                                            "phonenumber": query_get_user.phonenumber,
                                            "countrycode":query_get_user.countrycode,
                                            "user_email": query_get_user.email,
                                        }},
                                        status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message" :"Profile does not exists."}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)

###################################################################### Delete API for Profile ######################################################################
class Delete_profile(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    profile_id=openapi.Parameter('profile_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    def delete(self, request,):
        delete_profile_id = request.query_params.get('profile_id', None)

        if not delete_profile_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
       
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        query_id_check = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
        if str(query_id_check)==str(delete_profile_id):
            query_check_contact_id = ProfileTable.objects.filter(pk=delete_profile_id).exists()

            if query_check_contact_id:
                query_delete_contact = ProfileTable.objects.filter(pk=delete_profile_id).delete()            
                return Response({"Status": True, "message": "Profile deleted successfully"}, status=HTTP_200_OK)    
        else:
             return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)      


class RemoveAdd(generics.GenericAPIView): 
    permission_classes=[permissions.AllowAny, ]
    serializer_class=RemoveAddSerializer
    def put(self, request):
        invitation_code = request.data.get('invitation_code', None)
        isAdRemoved =  request.data.get('isAdRemoved', None)
        print(isAdRemoved)
        check_invitationcode=ProfileTable.objects.filter(Q(bride_invitation_code=invitation_code) | Q(groom_invitation_code=invitation_code)).exists()
        if not check_invitationcode:
            return Response({"Status": True, "message": "Something went wrong !"}, status=HTTP_200_OK)
        
        getUserId=ProfileTable.objects.get(Q(bride_invitation_code=invitation_code) | Q(groom_invitation_code=invitation_code)).id_id
        getAddRemove=UserTable.objects.get(id=getUserId).isAdRemoved
        print(getAddRemove)
        UpdateAddRemove=UserTable.objects.filter(id=getUserId).update(isAdRemoved=isAdRemoved)
        return Response({"Status": True, "message": "Advertisement removed successfully"}, status=HTTP_200_OK)
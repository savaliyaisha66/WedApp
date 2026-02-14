from .import_view import *
###################################################################### Add API for About ######################################################################
class About(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=AboutSerializer
    

    def post(self, request):  
        profile_id = request.data.get('profile_id', None)
        title = request.data.get('title', None)
        image = request.data.get('image', None)
        description = request.data.get('description', None)
        story_type = request.data.get('story_type', None)
        date_of_birth = request.data.get('date_of_birth', None)
        occupation = request.data.get('occupation', None)
        hobbies = request.data.get('hobbies', None)
        size = 12
        chars = string.digits + string.ascii_lowercase 
        about_id ="about" + ''.join(random.choice(chars) for _ in range(size))
        if not profile_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if not title:
            return Response({"Status": False, "message": "Please, Enter title."}, status=HTTP_200_OK)
        if not image:
            return Response({"Status": False, "message": "Please, Select image."}, status=HTTP_200_OK)
        if not description:
            return Response({"Status": False, "message": "Please, Enter description."}, status=HTTP_200_OK)
        if not story_type:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if len(title)>150:
            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
        if len(image)>256:
            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
        if len(story_type)>180:
            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
        if len(date_of_birth)>150:
            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
        if len(occupation)>254:
            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
        if len(hobbies)>254:
            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
        if image == "":
            return Response({"Status": False, "message": "Please, select valid image"}, status=HTTP_200_OK)
        
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        ##########end get token to id into header #############
        ######### Return response data ##############
        query_check_profile_id_token = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############   
        if str(query_check_profile_id_token) == str(profile_id):
            if story_type == "bride" or story_type == "groom" or story_type == "ourstory":
                query_check_type = AboutTable.objects.filter(profile_id_id=profile_id, story_type=story_type).exists()
                if query_check_type == True:
                    return Response({"Status": False, "message": "You have entered type is already exists."},
                                    status=HTTP_200_OK)
                else:
                    image_path = image.split('/')
                    for i in range(len(image_path)):
                        final_image = image_path[-1]
                        check_id = image_path[-1]
                    check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                    if not str(check_id) in str(get_token_to_id):
                        return Response({"Status": False, "message": "Image Path is not validd."},
                                        status=HTTP_200_OK)
                    if str(final_image) in str(check_image):
                        query_create_about_data = AboutTable.objects.create(about_id=about_id,profile_id_id=profile_id, title=title,
                                                                            image=image, description=description,
                                                                            story_type=story_type, date_of_birth=date_of_birth,
                                                                            occupation=occupation, hobbies=hobbies)
                        
                        return Response({"Status": True, "message": "About inserted successfully","isAdmin":True,"about": About_data(request),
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
                                                                                                            "user_email": query_get_user.email
                                                                                                            },
                                                                                                            "home":{"invitation_message":get_profile.invitation_message,
                                                                                                                    "images":get_profile.images,
                                                                                                                    "wedding_date":get_profile.wedding_date},
                                                                                                            "contacts":ContactData(request),
                                                                                                            "events": EventData(request),
                                                                                                            "album":Album_data(request),
                                                                                                            }, status=HTTP_200_OK)
                                                                                                        
                    else:
                        return Response({"Status": False, "message": "Enter Valid Image."}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message": "Please, Enter Correct type."}, status=HTTP_200_OK)

        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)  
###################################################################### Update API for About ######################################################################
class UpdateAbout(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication,]
    permission_classes=[permissions.IsAuthenticated, ]
    serializer_class=UpdateAboutSerializer

   
    def put(self, request):  
        profile_id = request.data.get('profile_id', None)
        title = request.data.get('title', None)
        image = request.data.get('image', None)
        description = request.data.get('description', None)
        story_type = request.data.get('story_type', None)
        date_of_birth = request.data.get('date_of_birth', None)
        occupation = request.data.get('occupation', None)
        hobbies = request.data.get('hobbies', None)
        about_id = request.data.get('about_id', None)
        if not about_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if not profile_id:
            return Response({"Status": False, "message": "Something went wrong !."}, status=HTTP_200_OK)
        if image == "":
            return Response({"Status": False, "message": "Please, Select valid image"}, status=HTTP_200_OK)
        
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        ######### Check token id and invitation id is match or not ##############
        ######### Return response data ##############
        query_check_profile_id_token = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############
        if str(query_check_profile_id_token) == str(profile_id):
            if about_id:
                query_check_about_id = AboutTable.objects.filter(pk=about_id)
                if not query_check_about_id:
                    return Response({"Status": False, "message": "About does not exists."}, status=HTTP_200_OK)
                else:
                    if title:
                        if len(title)>150:
                            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
                        query_update_about_data = AboutTable.objects.filter(pk=about_id).update(title=title)
                        if story_type=="bride":
                            query_update_bridename=ProfileTable.objects.filter(pk=profile_id).update(bride_name=title)
                        if story_type=="groom":
                            query_update_groomname=ProfileTable.objects.filter(pk=profile_id).update(groom_name=title)
                    if image:
                        if len(image)>256:
                            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
                        image_path = image.split('/')
                        for i in range(len(image_path)):
                            final_image = image_path[1]
                            check_id = image_path[1]
                        check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                        if not str(check_id) in str(get_token_to_id):
                            return Response({"Status": False, "message": "Image Pathhh is nott valid."}, 
                                            status=HTTP_200_OK)
                        if str(final_image) in str(check_image):
                            
                            query_update_about_data = AboutTable.objects.filter(pk=about_id).update(image=image)
                            if story_type=="bride":
                                query_update_bridename=ProfileTable.objects.filter(pk=profile_id).update(bride_image=image)
                            if story_type=="groom":
                                query_update_groomname=ProfileTable.objects.filter(pk=profile_id).update(groom_image=image)
                        else:
                            return Response({"Status": False, "message": "Image Path1nhi is not valid."}, 
                                            status=HTTP_200_OK)
                    if description:
                        query_update_about_data = AboutTable.objects.filter(pk=about_id).update(description=description)
                    if date_of_birth:
                        if len(date_of_birth)>150:
                            return Response({"Status": False, "message": "Please Enter valid value"}, status=HTTP_200_OK)
                        query_update_about_data = AboutTable.objects.filter(pk=about_id).update(date_of_birth=date_of_birth)
                    if occupation:
                        if len(occupation)>254:
                            return Response({"Status": False, "message": "Please Enter valid value"}, status=HTTP_200_OK)
                        query_update_about_data = AboutTable.objects.filter(pk=about_id).update(occupation=occupation)
                    if hobbies:
                        if len(hobbies)>254:
                            return Response({"Status": False, "message": "Please Enter valid value"}, status=HTTP_200_OK)
                        query_update_about_data = AboutTable.objects.filter(pk=about_id).update(hobbies=hobbies)
                    get_profile = ProfileTable.objects.get(id_id=get_token_to_id)  
                   
                    return Response({"Status": True, "message": "About Updated successfully","isAdmin":True, "about":About_data(request),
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
                                                                                            "user_email": query_get_user.email
                                                                                            },
                                                                                            "home":{"invitation_message":get_profile.invitation_message,
                                                                                                    "images":get_profile.images,
                                                                                                    "wedding_date":get_profile.wedding_date},
                                                                                            "contacts":ContactData(request),
                                                                                            "events": EventData(request),
                                                                                            "album":Album_data(request)},status=HTTP_200_OK)
                
            else:
                return Response({"Status": False, "message": "Please, Enter id to update about ."}, status=HTTP_200_OK)

        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK) 
###################################################################### get API for About ######################################################################
class About_profile_id(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    profile_id=openapi.Parameter('profile_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    about_id=openapi.Parameter('about_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    
    def get(self, request,):
        profile_id = request.query_params.get('profile_id', None)
        about_id = request.query_params.get('about_id', None)
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        query_id_check = ProfileTable.objects.get(id_id=get_token_to_id).profile_id
 
        if profile_id:           
            if str(query_id_check)==str(profile_id):
                query_check_profile_id = ProfileTable.objects.filter(pk=query_id_check).exists()
                if query_check_profile_id:
                    get_about = AboutTable.objects.filter(profile_id=query_id_check).values('about_id', 'title', 'story_type', 'image', 'description',
                                                                                            'date_of_birth', 'hobbies', 'occupation', 'profile_id')
                    return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl,"about": get_about},status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message" :"Profile does not exists "}, status=HTTP_200_OK)
            else:
                    return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        elif about_id:
            query_about_id_check = AboutTable.objects.filter(profile_id_id=query_id_check).values('about_id')          
            data = []
            for element in query_about_id_check:
                list_id = element['about_id']
                if list_id not in data:
                   data.append(list_id)
            new_lst = data 
            query_about=AboutTable.objects.filter(about_id=about_id).about_id__in=new_lst

            if about_id in query_about:
                query_check_about_id = AboutTable.objects.filter(pk=about_id).exists()
                if query_check_about_id:
                    get_about = AboutTable.objects.filter(about_id=about_id).values('about_id', 'title', 'story_type', 'image', 'description',
                                                                                            'date_of_birth', 'hobbies', 'occupation', 'profile_id')
                    return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "about": get_about},status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message" :"About does not exists"}, status=HTTP_200_OK)
            else:
                    return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
         
        else:
            return Response({"Status":False,"message":"Something went wrong !"},status=HTTP_200_OK)
        

###################################################################### Delete API for About ######################################################################
class Delete_about(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    about_id=openapi.Parameter('about_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
   
    def delete(self, request,):
        delete_about_id = request.query_params.get('about_id', None)


        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        ######### Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_about_id_check = AboutTable.objects.filter(profile_id_id=get_profile.profile_id).values('about_id') 
        
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        
        ######### end Return response data ##############
        ########## check about id ##############    
        about_id_data = []
        for element in query_about_id_check:
            list_id = element['about_id']
            if list_id not in about_id_data:
                about_id_data.append(list_id)
        new_lst = about_id_data 
        query_about=AboutTable.objects.filter(about_id=delete_about_id).about_id__in=new_lst
        ########## end check about id ##############
        if delete_about_id in query_about:
            query_check_about_id = AboutTable.objects.filter(pk=delete_about_id).exists()
            if query_check_about_id:
                about_image = AboutTable.objects.get(pk=delete_about_id).image
                full_about_image_path = str(settings.BASE_DIR) + '/' + about_image
                if os.path.exists(full_about_image_path):
                    os.remove(full_about_image_path)
                else:
                    pass
                query_delete_about = AboutTable.objects.filter(pk=delete_about_id).delete()
                get_about = AboutTable.objects.filter(profile_id=get_profile.profile_id).values('about_id',
                                                                                                    'profile_id',
                                                                                                    'title',
                                                                                                    'image',
                                                                                                    'description',
                                                                                                    'story_type',
                                                                                                    'date_of_birth',
                                                                                                    'occupation',
                                                                                                    'hobbies')
                return Response({"Status": True, "message": "About deleted successfully","isAdmin":True,"about": About_data(request),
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
                                                                                                    "user_email": query_get_user.email
                                                                                                    },
                                                                                                    "home":{"invitation_message":get_profile.invitation_message,
                                                                                                            "images":get_profile.images,
                                                                                                            "wedding_date":get_profile.wedding_date},
                                                                                                    "contacts":ContactData(request),
                                                                                                    "events": EventData(request),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
            else:
                return Response({"Status": True, "message": "About dose not exists"}, status=HTTP_200_OK)
        else:
                return Response({"Status": True, "message": "Something went wrong !"}, status=HTTP_200_OK)



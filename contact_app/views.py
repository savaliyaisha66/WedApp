from .import_view import *
###################################################################### Add API for Contact ######################################################################
class ContactAPI(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated, ])
    serializer_class=ContactSerializer
    
   
    def post(self, request):
        name = request.data.get('name')
        phonenumber = request.data.get('phonenumber')
        image = request.data.get('image')
        comment = request.data.get('comment')
        invitation_code = request.data.get('invitation_code')

        if not name:
            return Response({"Status": False, "message": "Please, Enter contact name."}, status=HTTP_200_OK)
        if not phonenumber:
            return Response({"Status": False, "message": "Please, Enter contact number."}, status=HTTP_200_OK)
        if not invitation_code:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        if image == "":
            return Response({"Status": False, "message": "Please, select valid image"}, status=HTTP_200_OK)
        if len(name)>256:
            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
        
        size = 12
        chars = string.digits + string.ascii_lowercase 
        contact_id ="contact" + ''.join(random.choice(chars) for _ in range(size))
        ################valid phonenumber #########################
        validMobile=phonenumbers.parse(phonenumber,None)
        number=validMobile.national_number
        countrycode=validMobile.country_code
        country_code="+" + str(countrycode)
        valid_mobile=phonenumbers.is_valid_number(validMobile)
        if not valid_mobile:
            return Response({"Status": False, "message": "Please enter valid mobile."}, status=HTTP_200_OK)
        ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        #####################################################

        query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
        query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
        
        if image:
            final_path = image.split('/')
            for i in range(len(final_path)):
                final_image = final_path[-1]
                print(final_image)
                check_id = final_path[-1]
                print(check_id)
            check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
            if not str(check_id) in str(get_token_to_id):
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
            if not str(final_image) in str(check_image):
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
        ######### Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        
        ######### Return response data ##############
        if str(invitation_code)==str(query_bride_code_check):
            query_create_contact = ContactTable.objects.create(contact_id=contact_id,name=name, phonenumber=number,countrycode=country_code, image=image,
                                                            comment=comment, invitation_code=query_bride_code_check)
            
           
            return Response({"Status": True, "message": "Contact details created successfully.","isAdmin":True,"contacts":Contact_Data_invitationcode(request,invitation_code),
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
                                                                                                "events": Event_Data_invitationcode(request,invitation_code),
                                                                                                "album":Album_data(request)}, status=HTTP_200_OK)
        elif str(invitation_code)==str(query_groom_code_check):
            query_create_contact = ContactTable.objects.create(contact_id=contact_id,name=name, phonenumber=number,countrycode=country_code, image=image,
                                                            comment=comment, invitation_code=query_groom_code_check)
            
            return Response({"Status": True, "message": "Contact details created successfully.","isAdmin":True,"contacts":Contact_Data_invitationcode(request,invitation_code),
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
                                                                                                "events": Event_Data_invitationcode(request,invitation_code),
                                                                                                "album":Album_data(request)}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
###################################################################### Update API for Contact ######################################################################
class UpdateContactAPI(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated, ])
    serializer_class=UpdateContactSerializer
    
   
    def put(self, request):
        name = request.data.get('name')
        phonenumber = request.data.get('phonenumber')
        image = request.data.get('image')
        comment = request.data.get('comment')
        invitation_code = request.data.get('invitation_code')
        contact_id = request.data.get('contact_id')
        if not contact_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
         ########## get token to id into header #############
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        #####################################################
        ######### Return response data ##############
        query_check_profile_id= ProfileTable.objects.get(id_id=get_token_to_id).profile_id
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############
        #########invitation_code check ##############
        query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
        query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
        #########end invitation_code check ##############
        if str(invitation_code)==str(query_bride_code_check):
            query_check_id = ContactTable.objects.filter(contact_id=contact_id)
            if query_check_id:
                if name:
                    if len(name)>256:
                        return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
                    query_update_contact_name = ContactTable.objects.filter(pk=contact_id).update(name=name)
                if phonenumber:
                    validMobile=phonenumbers.parse(phonenumber)
                    valid_mobile=phonenumbers.is_valid_number(validMobile)
                    number=validMobile.national_number
                    countrycode=validMobile.country_code
                    country_code="+" + str(countrycode)
                    if not valid_mobile:
                        return Response({"Status": False, "message": "Please enter valid mobile."}, status=HTTP_200_OK)
                    query_update_contact_no = ContactTable.objects.filter(pk=contact_id).update(phonenumber=number,countrycode=country_code)
                if image:
                    final_path = image.split('/')
                    for i in range(len(final_path)):
                        final_image = final_path[-1]
                        check_id = final_path[-1]
                    check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                    if not str(check_id) in str(get_token_to_id):
                        return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                    if not str(final_image) in str(check_image):
                        return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                    contactimage = ContactTable.objects.get(pk=contact_id).image
                    if str(contactimage)==str(image):
                        query_update_contact_image = ContactTable.objects.filter(pk=contact_id).update(image=image)
                    else :   
                        full_contact_image_path = settings.BASE_DIR + '/' + contactimage
                        if os.path.exists(full_contact_image_path):
                            os.remove(full_contact_image_path)
                        else:
                            pass
                        query_update_contact_image = ContactTable.objects.filter(pk=contact_id).update(image=image)
                if comment:
                    query_update_contact_comment = ContactTable.objects.filter(pk=contact_id).update(comment=comment)
                if invitation_code:
                    query_update_invitation_code = ContactTable.objects.filter(pk=contact_id).update(invitation_code=query_bride_code_check)
                
                return Response({"Status": True, "message": "Contact details updated successfully.","isAdmin":True,"contacts":Contact_Data_invitationcode(request,invitation_code),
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
                                                                                                "events": Event_Data_invitationcode(request,invitation_code),
                                                                                                "album":Album_data(request)}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)  
        elif str(invitation_code)==str(query_groom_code_check): 
            query_check_id = ContactTable.objects.filter(contact_id=contact_id)
            if query_check_id:
                if name:
                    query_update_contact_name = ContactTable.objects.filter(pk=contact_id).update(name=name)
                if phonenumber:
                    validMobile=phonenumbers.parse(phonenumber)
                    valid_mobile=phonenumbers.is_valid_number(validMobile)
                    number=validMobile.national_number
                    countrycode=validMobile.country_code
                    country_code="+" + str(countrycode)
                    if not valid_mobile:
                        return Response({"Status": False, "message": "Please enter valid mobile."}, status=HTTP_200_OK)
                    query_update_contact_no = ContactTable.objects.filter(pk=contact_id).update(phonenumber=number,countrycode=country_code)
                if image:
                    final_path = image.split('/')
                    for i in range(len(final_path)):
                        final_image = final_path[2]
                        check_id = final_path[1]
                    check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                    if not str(check_id) in str(get_token_to_id):
                        return Response({"Status": False, "message": "Image Path of id is not valid."}, status=HTTP_200_OK)
                    if not str(final_image) in str(check_image):
                        return Response({"Status": False, "message": "Please,Image Path is not valid."}, status=HTTP_200_OK)
                    contactimage = ContactTable.objects.get(pk=contact_id).image
                    if str(contactimage)==str(image):
                        query_update_contact_image = ContactTable.objects.filter(pk=contact_id).update(image=image)
                    else :   
                        full_contact_image_path = settings.BASE_DIR + '/' + contactimage
                        if os.path.exists(full_contact_image_path):
                            os.remove(full_contact_image_path)
                        else:
                            pass
                        query_update_contact_image = ContactTable.objects.filter(pk=contact_id).update(image=image)
                if comment:
                    query_update_contact_comment = ContactTable.objects.filter(pk=contact_id).update(comment=comment)
                if invitation_code:
                    query_update_invitation_code = ContactTable.objects.filter(pk=contact_id).update(invitation_code=query_groom_code_check)
                
                return Response({"Status": True, "message": "Contact details updated successfully.","isAdmin":True,"contacts":Contact_Data_invitationcode(request,invitation_code),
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
                                                                                                "events":Event_Data_invitationcode(request,invitation_code),
                                                                                                "album":Album_data(request)}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK) 
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK) 
###################################################################### get API for Contact ######################################################################
class Contact_details_invitationCode(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    invitationCode=openapi.Parameter('invitationCode',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    contact_id=openapi.Parameter('contact_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    @swagger_auto_schema(tags=["Contact"],operation_summary="Get contact using invitaion code",manual_parameters=[invitationCode,contact_id])
    def get(self, request,):
        invitation_code = request.query_params.get('invitationCode', None)
        contact_id = request.query_params.get('contact_id', None)

        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        
        query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
        query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code

        if invitation_code:
            if str(invitation_code)==str(query_groom_code_check):
                get_contact = ContactTable.objects.filter(invitation_code=invitation_code).values('contact_id', 'name', 'phonenumber', 'countrycode','image',
                                                                                                'comment', 'invitation_code')
                
                return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Contact": get_contact}, 
                                status=HTTP_200_OK) 
            elif str(invitation_code)==str(query_bride_code_check):
                get_contact = ContactTable.objects.filter(invitation_code=invitation_code).values('contact_id', 'name',  'phonenumber', 'countrycode', 'image',
                                                                                                'comment', 'invitation_code')
                
                return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Contact": get_contact}, 
                                status=HTTP_200_OK) 
            else:
                return Response({"Status": False, "message": "Invalid invitation_code."}, status=HTTP_200_OK)
        if contact_id:
            query_contact_id_check = ContactTable.objects.filter(Q(invitation_code=query_bride_code_check) |Q(invitation_code=query_groom_code_check)).values('contact_id')          
            data = []
            for element in query_contact_id_check:
                list_id = element['contact_id']
                if list_id not in data:
                   data.append(list_id)
            new_lst = data 
            query_contact=ContactTable.objects.filter(invitation_code=invitation_code).contact_id__in=new_lst
            if contact_id in query_contact:
        
                query_check_contact_id_exists = ContactTable.objects.filter(pk=contact_id).exists()
                
                if not query_check_contact_id_exists:
                    return Response({"Status": False, "message": "Contact dose not exists."}, status=HTTP_200_OK)
                
                get_contact = ContactTable.objects.filter(pk=contact_id).values('contact_id', 'name',  'phonenumber', 'countrycode', 'image',
                                                                                                'comment', 'invitation_code')
                
                return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Contact": get_contact}, 
                                status=HTTP_200_OK)  
            else:
                return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
###################################################################### Delete API for Contact ######################################################################
class Delete_contact(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    contact_id=openapi.Parameter('contact_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    @swagger_auto_schema(tags=["Contact"],operation_summary="Delete contact using id",manual_parameters=[contact_id])
    def delete(self, request,):
        delete_contact_id = request.query_params.get('contact_id', None)

        if not delete_contact_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        #########invitation_code check ##############
        query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
        query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
        #########end invitation_code check ##############
        ######### Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        ######### end Return response data ##############
        ########## check album id ##############
        query_contact_id_check = ContactTable.objects.filter(Q(invitation_code=query_bride_code_check) |Q(invitation_code=query_groom_code_check)).values('contact_id')          
        data = []
        for element in query_contact_id_check:
            list_id = element['contact_id']
            if list_id not in data:
                data.append(list_id)
        new_lst = data 
        query_contact=ContactTable.objects.filter(Q(invitation_code=query_bride_code_check) |Q(invitation_code=query_groom_code_check)).contact_id__in=new_lst
        ########## end check album id ##############

        if delete_contact_id in query_contact:
            query_check_contact_id = ContactTable.objects.filter(pk=delete_contact_id).exists()

            if query_check_contact_id:
                
                contact_image = ContactTable.objects.get(pk=delete_contact_id).image
                invitation_code = ContactTable.objects.get(pk=delete_contact_id).invitation_code

                full_contact_image_path = str(settings.BASE_DIR) + '/' + contact_image
                
                if os.path.exists(full_contact_image_path):
                    os.remove(full_contact_image_path)
                else:
                    pass
                if str(invitation_code)==str(query_bride_code_check):
                    query_delete_contact = ContactTable.objects.filter(pk=delete_contact_id).delete()
                    return Response({"Status": True, "message": "Contact deleted successfully","isAdmin":True,"contacts":Contact_Data_invitationcode(request,invitation_code),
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
                                                                                                    "events":Event_Data_invitationcode(request,invitation_code),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
                elif str(invitation_code)==str(query_groom_code_check): 
                    query_delete_contact = ContactTable.objects.filter(pk=delete_contact_id).delete()
                    return Response({"Status": True, "message": "Contact deleted successfully","isAdmin":True,"contacts":Contact_Data_invitationcode(request,invitation_code),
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
                                                                                                    "events":Event_Data_invitationcode(request,invitation_code),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)                                                                              
            else:
                return Response({"Status": True, "message": "Contact dose not exists"}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)  

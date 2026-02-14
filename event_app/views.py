from .import_view import *
from datetime import datetime
###################################################################### Add API for Event ######################################################################
class Event(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated, ])
    serializer_class=EventSerializer
   
    def post(self, request):
        invitation_code = request.data.get('invitation_code')
        event_name = request.data.get('event_name')
        event_image = request.data.get('event_image')
        event_address = request.data.get('event_address')
        event_start_date = request.data.get('event_start_date')
        event_end_date = request.data.get('event_end_date')
        event_host_name = request.data.get('event_host_name')
        event_host_image = request.data.get('event_host_image')
        event_latitude = request.data.get('event_latitude')
        event_longitude = request.data.get('event_longitude')

        
        try:
            start_date = datetime.strptime(str(event_start_date), '%Y-%m-%d %H:%M:%S')
            event_start_date = start_date.timestamp() * 1
            gmt = time.gmtime() 
            event_end_date=calendar.timegm(gmt)  
            size = 12
            chars = string.digits + string.ascii_lowercase 
            event_id ="event" + ''.join(random.choice(chars) for _ in range(size))
            ########## get token to id into header #############
            header = request.META.get("HTTP_AUTHORIZATION")[6:]
            get_token_to_id = Token.objects.get(key=header).user.id
            #####################################################
            #########invitation_code check ##############
            query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
            query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
            #########end invitation_code check ##############
            
            if event_image == "":
                return Response({"Status": False, "message": "Please, select valid image"}, status=HTTP_200_OK)
            if event_host_image == "":
                return Response({"Status": False, "message": "Please, select valid image"}, status=HTTP_200_OK)

            final_path = event_image.split('/')
            for i in range(len(final_path)):
                final_image = final_path[-1]
                check_id = final_path[-1]
            check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
            if not str(check_id) in str(get_token_to_id):
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
            if not str(final_image) in str(check_image):
                return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
            if event_host_image:
                final_path = event_host_image.split('/')
                for i in range(len(final_path)):
                    final_image = final_path[-1]
                    check_id = final_path[-1]
                check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                if not str(check_id) in str(get_token_to_id):
                    return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                if not str(final_image) in str(check_image):
                    return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
            ######### Return response data ##############
            get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
            get_home = ProfileTable.objects.filter(profile_id=get_profile.profile_id).values('invitation_message', 'images')
            query_get_user = UserTable.objects.get(id=get_token_to_id)
            
            ######### end Return response data ##############
            if str(invitation_code)==str(query_groom_code_check):
                query_create_event = EventTable.objects.create(event_id=event_id,invitation_code=query_groom_code_check, event_name=event_name,
                                                            event_image=event_image, event_address=event_address,
                                                            event_start_date=event_start_date, event_end_date=event_end_date,
                                                            event_host_name=event_host_name,
                                                            event_host_image=event_host_image,
                                                            event_latitude=event_latitude, event_longitude=event_longitude)
                return Response({"Status": True, "message": "Event created successfully.","isAdmin":True,"events":Event_Data_invitationcode(request,invitation_code),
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
                                                                                                    "contacts": Contact_Data_invitationcode(request,invitation_code),
                                                                                                    # "Events": get_events,
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
            elif str(invitation_code)==str(query_bride_code_check):
                query_create_event = EventTable.objects.create(event_id=event_id,invitation_code=query_bride_code_check, event_name=event_name,
                                                            event_image=event_image, event_address=event_address,
                                                            event_start_date=event_start_date, event_end_date=event_end_date,
                                                            event_host_name=event_host_name,
                                                            event_host_image=event_host_image,
                                                            event_latitude=event_latitude, event_longitude=event_longitude)
                
                
                return Response({"Status": True, "message": "Event created successfully.","isAdmin":True,"events":Event_Data_invitationcode(request,invitation_code),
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
                                                                                                    "contacts": Contact_Data_invitationcode(request,invitation_code),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        except ValueError:
            return Response({"Status": False, "message": "Enter valid date"}, status=HTTP_200_OK)


###################################################################### Update API for Event ######################################################################
class UpdateEvent(generics.GenericAPIView):
    authentication_classes([TokenAuthentication])
    permission_classes([permissions.IsAuthenticated, ])
    serializer_class=UpdateEventSerializer
    @swagger_auto_schema(tags=["Event"],operation_summary="update event")
    
    def put(self, request):
        invitation_code = request.data.get('invitation_code')
        event_name = request.data.get('event_name')
        event_image = request.data.get('event_image')
        event_address = request.data.get('event_address')
        event_start_date = request.data.get('event_start_date')
        event_end_date = request.data.get('event_end_date')
        event_host_name = request.data.get('event_host_name')
        event_host_image = request.data.get('event_host_image')
        event_latitude = request.data.get('event_latitude')
        event_longitude = request.data.get('event_longitude')
        event_id = request.data.get('event_id')
        try:
            start_date = datetime.strptime(event_start_date, '%Y-%m-%d %H:%M')
            event_start_date = start_date.timestamp() * 1
            gmt = time.gmtime() 
            event_end_date=calendar.timegm(gmt)
            ########## get token to id into header #############
            header = request.META.get("HTTP_AUTHORIZATION")[6:]
            get_token_to_id = Token.objects.get(key=header).user.id
            #####################################################
            ######### invitation_code check ##############
            query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
            query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code 
            #########end invitation_code check ##############
            ######### Return response data ##############
            get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
            query_get_user = UserTable.objects.get(id=get_token_to_id)
            
            ######### end Return response data ##############
            if event_image == "":
                return Response({"Status": False, "message": "Please, select valid image"}, status=HTTP_200_OK)
        
            if event_id:
                if str(invitation_code)==str(query_groom_code_check):
                    query_check_event_id = EventTable.objects.filter(pk=event_id)
                    if not query_check_event_id:
                        return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
                    if invitation_code:
                        query_update_invitation_code = EventTable.objects.filter(pk=event_id).update(invitation_code=invitation_code)
                    if event_name:
                        if len(event_name)>256:
                            return Response({"Status": False, "message": "Please enter valid value"}, status=HTTP_200_OK)
                        query_update_eventname = EventTable.objects.filter(pk=event_id).update(event_name=event_name)
                    if event_image:
                        final_path = event_image.split('/')
                        for i in range(len(final_path)):
                            final_image = final_path[2]
                            check_id = final_path[1]
                        check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                        if not str(check_id) in str(get_token_to_id):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        if not str(final_image) in str(check_image):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        eventimage = EventTable.objects.get(pk=event_id).event_image
                        if str(eventimage)==str(event_image):
                            query_update_eventimage = EventTable.objects.filter(pk=event_id).update(event_image=event_image)
                        else :   
                            full_event_image_path = settings.BASE_DIR + '/' + eventimage
                            if os.path.exists(full_event_image_path):
                                os.remove(full_event_image_path)
                            else:
                                pass
                            query_update_eventimage = EventTable.objects.filter(pk=event_id).update(event_image=event_image)
                    if event_address:
                        query_update_eventaddress = EventTable.objects.filter(pk=event_id).update(event_address=event_address)
                    if event_end_date:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_end_date=event_end_date)
                    if event_host_name:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_host_name=event_host_name)
                    if event_host_image:
                        final_path = event_host_image.split('/')
                        for i in range(len(final_path)):
                            final_image = final_path[2]
                            check_id = final_path[1]
                        check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                        if not str(check_id) in str(get_token_to_id):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        if not str(final_image) in str(check_image):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        event_hostimage = EventTable.objects.get(pk=event_id).event_host_image
                        if str(event_hostimage)==str(event_host_image):
                            query_update_event = EventTable.objects.filter(pk=event_id).update(event_host_image=event_host_image)
                        else :   
                            full_event_hostimage_path = settings.BASE_DIR + '/' + event_hostimage
                            if os.path.exists(full_event_hostimage_path):
                                os.remove(full_event_hostimage_path)
                            else:
                                pass
                            query_update_event = EventTable.objects.filter(pk=event_id).update(event_host_image=event_host_image)
                    if event_latitude:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_latitude=event_latitude)
                    if event_longitude:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_longitude=event_longitude)
                    if event_start_date:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_start_date=event_start_date)
                    return Response({"Status": True, "message": "Event updated successfully.","isAdmin":True,"events":Event_Data_invitationcode(request,invitation_code),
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
                                                                                                    "contacts": Contact_Data_invitationcode(request,invitation_code),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
                    
                elif str(invitation_code)==str(query_bride_code_check):
                    query_check_event_id = EventTable.objects.filter(pk=event_id)
                    if not query_check_event_id:
                        return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
                    if invitation_code:
                        query_update_invitation_code = EventTable.objects.filter(pk=event_id).update(invitation_code=invitation_code)
                    if event_name:
                        query_update_eventname = EventTable.objects.filter(pk=event_id).update(event_name=event_name)
                    if event_image:
                        final_path = event_image.split('/')
                        for i in range(len(final_path)):
                            final_image = final_path[2]
                            check_id = final_path[1]
                        check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                        if not str(check_id) in str(get_token_to_id):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        if not str(final_image) in str(check_image):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        eventimage = EventTable.objects.get(pk=event_id).event_image
                        if str(eventimage)==str(event_image):
                            query_update_eventimage = EventTable.objects.filter(pk=event_id).update(event_image=event_image)
                        else :   
                            full_event_image_path = settings.BASE_DIR + '/' + eventimage
                            if os.path.exists(full_event_image_path):
                                os.remove(full_event_image_path)
                            else:
                                pass
                            query_update_eventimage = EventTable.objects.filter(pk=event_id).update(event_image=event_image)
                    if event_address:
                        query_update_eventaddress = EventTable.objects.filter(pk=event_id).update(event_address=event_address)
                    if event_end_date:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_end_date=event_end_date)
                    if event_host_name:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_host_name=event_host_name)
                    if event_host_image:
                        final_path = event_host_image.split('/')
                        for i in range(len(final_path)):
                            final_image = final_path[2]
                            check_id = final_path[1]
                        check_image = os.listdir(settings.MEDIA_ROOT + '/' + str(get_token_to_id))
                        if not str(check_id) in str(get_token_to_id):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        if not str(final_image) in str(check_image):
                            return Response({"Status": False, "message": "Image Path is not valid."}, status=HTTP_200_OK)
                        event_hostimage = EventTable.objects.get(pk=event_id).event_host_image
                        if str(event_hostimage)==str(event_host_image):
                            query_update_event = EventTable.objects.filter(pk=event_id).update(event_host_image=event_host_image)
                        else :   
                            full_event_hostimage_path = settings.BASE_DIR + '/' + event_hostimage
                            if os.path.exists(full_event_hostimage_path):
                                os.remove(full_event_hostimage_path)
                            else:
                                pass
                            query_update_event = EventTable.objects.filter(pk=event_id).update(event_host_image=event_host_image)
                    if event_latitude:
                        
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_latitude=event_latitude)
                    if event_longitude:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_longitude=event_longitude)
                    if event_start_date:
                        query_update_event = EventTable.objects.filter(pk=event_id).update(event_start_date=event_start_date)
                    return Response({"Status": True, "message": "Event updated successfully.","isAdmin":True,"events":Event_Data_invitationcode(request,invitation_code),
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
                                                                                                    "contacts":Contact_Data_invitationcode(request,invitation_code),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        except ValueError:
            return Response({"Status": False, "message": "Enter valid date"}, status=HTTP_200_OK)
 ########## Add API for Event ##########      
###################################################################### Get API for Event ######################################################################
class Event_details_invitationCode(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    invitationCode=openapi.Parameter('invitationCode',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    event_id=openapi.Parameter('event_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    @swagger_auto_schema(tags=["Event"],operation_summary="Get event using invitaion code",manual_parameters=[invitationCode,event_id])
    def get(self, request, ):
        invitation_code = request.query_params.get('invitationCode', None)
        event_id=request.query_params.get('event_id',None)
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
        query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
        if invitation_code:
            if str(invitation_code)==str(query_groom_code_check):
                get_events = EventTable.objects.filter(invitation_code=invitation_code).values('event_id', 'invitation_code',
                                                                                            'event_name',
                                                                                            'event_image',
                                                                                            'event_address',
                                                                                            'event_start_date',
                                                                                            'event_end_date',
                                                                                            'event_host_name',
                                                                                            'event_host_image',
                                                                                            'event_latitude',
                                                                                            'event_longitude')
                return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Events": get_events}, 
                                status=HTTP_200_OK)
            elif str(invitation_code)==str(query_bride_code_check):
                get_events = EventTable.objects.filter(invitation_code=invitation_code).values('event_id', 'invitation_code',
                                                                                            'event_name',
                                                                                            'event_image',
                                                                                            'event_address',
                                                                                            'event_start_date',
                                                                                            'event_end_date',
                                                                                            'event_host_name',
                                                                                            'event_host_image',
                                                                                            'event_latitude',
                                                                                            'event_longitude')
                return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Events": get_events}, 
                                status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        elif event_id:
            query_event_id_check = EventTable.objects.filter(Q(invitation_code=query_bride_code_check) |Q(invitation_code=query_groom_code_check)).values('event_id')          
            data = []
            for element in query_event_id_check:
                list_id = element['event_id']
                if list_id not in data:
                   data.append(list_id)
            new_lst = data 
            query_event=EventTable.objects.filter(invitation_code=invitation_code).event_id__in=new_lst
            if event_id in query_event:
            
                query_check_event_id = EventTable.objects.filter(pk=event_id).exists()
                
                if query_check_event_id:
                    get_events = EventTable.objects.filter(pk=event_id).values('event_id', 'invitation_code',
                                                                                            'event_name',
                                                                                            'event_image',
                                                                                            'event_address',
                                                                                            'event_start_date',
                                                                                            'event_end_date',
                                                                                            'event_host_name',
                                                                                            'event_host_image',
                                                                                            'event_latitude',
                                                                                            'event_longitude')
                    return Response({"Status": True, "message": "Fetch data successfully", "Baseurl": Baseurl, "Events": get_events}, 
                            status=HTTP_200_OK)
                else:
                    return Response({"Status": False, "message": "Event dose not exists"}, status=HTTP_200_OK)
            else:
                return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
        else :
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
###################################################################### Delete API for Event ######################################################################
class Delete_event(generics.GenericAPIView):
    authentication_classes=[TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated, ]
    event_id=openapi.Parameter('event_id',in_=openapi.IN_QUERY,type=openapi.TYPE_STRING)
    @swagger_auto_schema(tags=["Event"],operation_summary="Delete event using id",manual_parameters=[event_id])
    def delete(self, request,):
        delete_event_id = request.query_params.get('event_id', None)

        if not delete_event_id:
            return Response({"Status": False, "message": "Something went wrong !"}, status=HTTP_200_OK)
        header = request.META.get("HTTP_AUTHORIZATION")[6:]
        get_token_to_id = Token.objects.get(key=header).user.id
        ######### invitation_code check ##############
        query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
        query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
        #########end invitation_code check ##############
        ######### Return response data ##############
        get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
        query_get_user = UserTable.objects.get(id=get_token_to_id)
        
        ######### end Return response data ##############
        ########## check album id ##############
        query_event_id_check = EventTable.objects.filter(Q(invitation_code=query_bride_code_check) |Q(invitation_code=query_groom_code_check)).values('event_id')          
        data = []
        for element in query_event_id_check:
            list_id = element['event_id']
            if list_id not in data:
                data.append(list_id)
        new_lst = data 
        
        query_event=EventTable.objects.filter(Q(invitation_code=query_bride_code_check) |Q(invitation_code=query_groom_code_check)).event_id__in=new_lst
        ########## end check album id ##############

        if delete_event_id in query_event:
            
            query_check_event_id = EventTable.objects.filter(pk=delete_event_id).exists()

            if query_check_event_id:
                
                event_image = EventTable.objects.get(pk=delete_event_id).event_image
                invitation_code = EventTable.objects.get(pk=delete_event_id).invitation_code
                full_event_image_path = settings.BASE_DIR + '/' + event_image
                
                if os.path.exists(full_event_image_path):
                    os.remove(full_event_image_path)
                else:
                    pass
                if str(invitation_code)==str(query_bride_code_check):
                    query_delete_event = EventTable.objects.filter(pk=delete_event_id).delete()
                    return Response({"Status": True, "message": "Event deleted successfully","isAdmin":True,"events":Event_Data_invitationcode(request,invitation_code),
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
                                                                                                    "contacts":Contact_Data_invitationcode(request,invitation_code),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
                if str(invitation_code)==str(query_groom_code_check):
                    query_delete_event = EventTable.objects.filter(pk=delete_event_id).delete()
                    return Response({"Status": True, "message": "Event deleted successfully","isAdmin":True,"events":Event_Data_invitationcode(request,invitation_code),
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
                                                                                                    "contacts":Contact_Data_invitationcode(request,invitation_code),
                                                                                                    "album":Album_data(request)}, status=HTTP_200_OK)
            else:
                return Response({"Status": True, "message": "Something went wrong !"}, status=HTTP_200_OK)
        else:
            return Response({"Status": False, "message" :"Something went wrong !"}, status=HTTP_200_OK)
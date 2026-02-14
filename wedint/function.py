
from .import_view import *

from datetime import datetime
from time import gmtime, strftime
def Event_start_date(event_start_date):
    dt_object = datetime.utcfromtimestamp(event_start_date)
    date=dt_object.strftime("%a %b %d %Y %H:%M:%S")
    return date

def Event_Data_invitationcode(request,invitation_code):
    header = request.META.get("HTTP_AUTHORIZATION")[6:]
    get_token_to_id = Token.objects.get(key=header).user.id
    query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
    query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
    if str(query_bride_code_check) == str(invitation_code):
        add_event_startdate=[]

        get_event=EventTable.objects.filter(invitation_code=query_bride_code_check).values('event_id', 'invitation_code',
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
    else:
        add_event_startdate=[]

        get_event=EventTable.objects.filter(invitation_code=query_groom_code_check).values('event_id', 'invitation_code',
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
def Contact_Data_invitationcode(request,invitation_code):
    header = request.META.get("HTTP_AUTHORIZATION")[6:]
    get_token_to_id = Token.objects.get(key=header).user.id
    query_bride_code_check=ProfileTable.objects.get(id_id=get_token_to_id).bride_invitation_code
    query_groom_code_check=ProfileTable.objects.get(id_id=get_token_to_id).groom_invitation_code
    if str(query_bride_code_check) ==str(invitation_code):
        get_contact=ContactTable.objects.filter(invitation_code=query_bride_code_check).values('contact_id','name','phonenumber','countrycode','image','comment','invitation_code').order_by('-created_at')    
        return get_contact
    if str(query_groom_code_check)==str(invitation_code):
        get_contact=ContactTable.objects.filter(invitation_code=query_groom_code_check).values('contact_id','name','phonenumber','countrycode','image','comment','invitation_code').order_by('-created_at')
        return get_contact
def Album_data(request):
    header = request.META.get("HTTP_AUTHORIZATION")[6:]
    get_token_to_id = Token.objects.get(key=header).user.id
    get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
    add_album_data = []
    get_album = AlbumTable.objects.filter(profile_id_id=get_profile.profile_id).values('album_id', 'name', 
                                                                                'cover_image', 'profile_id')
    for i in get_album:
        get_albumMedia = AlbumMediaTable.objects.filter(album_id_id=i['album_id']).values('albumMedia_id', 'album_images', 'media_type', 'album_id').order_by('-created_at')
        i.__setitem__('AlbumMedia', get_albumMedia)
        add_album_data.append(i) 
    return add_album_data
def About_data(request):
    header = request.META.get("HTTP_AUTHORIZATION")[6:]
    get_token_to_id = Token.objects.get(key=header).user.id
    get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
    get_about = AboutTable.objects.filter(profile_id=get_profile.profile_id).values('about_id','profile_id',
                                                                                    'title',
                                                                                    'image',
                                                                                    'description',
                                                                                    'story_type',
                                                                                    'date_of_birth',
                                                                                    'occupation',
                                                                                    'hobbies')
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
    return groom_data
def ContactData(request):
    header = request.META.get("HTTP_AUTHORIZATION")[6:]
    get_token_to_id = Token.objects.get(key=header).user.id
    get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
    get_contact=ContactTable.objects.filter(Q(invitation_code=get_profile.bride_invitation_code) |Q(invitation_code=get_profile.groom_invitation_code)).values('contact_id','name','phonenumber','countrycode','image','comment','invitation_code').order_by('-created_at')

    return get_contact
def EventData(request):
    header = request.META.get("HTTP_AUTHORIZATION")[6:]
    get_token_to_id = Token.objects.get(key=header).user.id

    add_event_startdate=[]
    get_profile = ProfileTable.objects.get(id_id=get_token_to_id)
    get_event=EventTable.objects.filter(Q(invitation_code=get_profile.bride_invitation_code) |Q(invitation_code=get_profile.groom_invitation_code)).values('event_id', 'invitation_code',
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
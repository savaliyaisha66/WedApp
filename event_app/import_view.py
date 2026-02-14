
from rest_framework.decorators import api_view
from django.http import HttpRequest, HttpResponse, JsonResponse
from rest_framework.views import APIView
from rest_framework.renderers import JSONRenderer
from rest_framework.response import Response
from .models import UserTable, ProfileTable, AboutTable, AlbumTable, AlbumMediaTable, ContactTable, EventTable
from rest_framework.authentication import TokenAuthentication, BaseAuthentication
from rest_framework import status, views, permissions, generics, mixins, viewsets, filters 
from rest_framework.decorators import authentication_classes, permission_classes, renderer_classes
from rest_framework_swagger import renderers as swagger_renderer
from rest_framework import renderers
from rest_framework.decorators import parser_classes, api_view
from rest_framework.parsers import MultiPartParser, FormParser,  JSONParser
from rest_framework.status import HTTP_200_OK, HTTP_400_BAD_REQUEST, HTTP_404_NOT_FOUND,HTTP_400_BAD_REQUEST, HTTP_409_CONFLICT, HTTP_403_FORBIDDEN
from django.db.models import Q
from django.conf import settings
from rest_framework.authtoken.models import Token
from django.urls import resolve
import random
import string
import os
import sys
import datetime
import json
import time
import re
from drf_yasg import openapi
from drf_yasg.openapi import Schema, TYPE_OBJECT, TYPE_STRING, TYPE_ARRAY
from drf_yasg.utils import swagger_auto_schema,swagger_serializer_method
from .serializers import EventSerializer,UpdateEventSerializer
import coreapi
from django_filters.rest_framework import DjangoFilterBackend
from wedint.baseurl import *
from datetime import datetime
from time import gmtime, strftime
from wedint.function import *
import calendar

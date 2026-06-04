from .models import Video, MediaType, Pictures
# serializer view
from rest_framework.generics import ListAPIView
from rest_framework import permissions
from .serializers import VideoSerializer, PictureSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404
from django.db.models import Q
from rest_framework.pagination import PageNumberPagination







# serilizer   
#=============================================================================================
# class SchoolVideosView(ListAPIView):
#     permission_classes = (permissions.AllowAny, )
#     queryset = Video.objects.all()
#     serializer_class = VideoSerializer
#     filter_backends = [DjangoFilterBackend]
#     pagination_class = PageNumberPagination
#     pagination_class.page_size = 12

#     def get_queryset(self):
#         queryset = Video.objects.filter(Q(is_active=True) & Q(media_type__slug='school'))
#         return queryset

class VideosView(ListAPIView):
    permission_classes = (permissions.AllowAny, )
    queryset = Video.objects.all()
    serializer_class = VideoSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active', 'media_type__slug']
    # pagination_class = PageNumberPagination
    # pagination_class.page_size = 12


class PicturesView(ListAPIView):
    permission_classes = (permissions.AllowAny, )
    queryset = Pictures.objects.all()
    serializer_class = PictureSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active', 'media_type__slug']
    # pagination_class = PageNumberPagination
    # pagination_class.page_size = 12



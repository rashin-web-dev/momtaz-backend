
from .models import Language, Book, Course
# serializer view
from rest_framework.generics import ListAPIView
from rest_framework import permissions
from .serializers import CourseSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404





# serilizer   
#=============================================================================================
class CourseView(ListAPIView):
    permission_classes = (permissions.AllowAny, )
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active', 'level']
    pagination_class = None

#=============================================================================================
class CourseDetailView(ListAPIView):
    permission_classes = (permissions.AllowAny, )
    serializer_class = CourseSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active', 'level']
    pagination_class = None

    def get_queryset(self):
        slug = self.kwargs['slug']
        queryset = get_object_or_404(Course, slug=slug)
        return queryset
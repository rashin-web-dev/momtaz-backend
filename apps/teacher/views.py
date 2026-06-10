from .models import Teacher, TeacherStudentCumment
# serializer view
from rest_framework.generics import ListAPIView
from rest_framework import permissions
from .serializers import TeacherSerializer, TeacherStudentCummentSerializer
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.generics import ListAPIView
from rest_framework.response import Response
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404
from django.db.models import Q
from rest_framework.pagination import PageNumberPagination
from rest_framework.views import APIView




class TeachersView(ListAPIView):
    permission_classes = (permissions.AllowAny, )
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active',]
    pagination_class = None

    # pagination_class = PageNumberPagination
    # pagination_class.page_size = 6


class TeacherDetailView(ListAPIView):
    permission_classes = (permissions.AllowAny, )
    serializer_class = TeacherSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['is_active',]
    pagination_class = None

    def get_queryset(self):
        slug = self.kwargs['slug']
        queryset = get_object_or_404(Teacher, slug=slug)
        return queryset



class CommentView(APIView):
    def post(self, request):
        ser_data = TeacherStudentCummentSerializer(data=request.POST)
        if ser_data.is_valid():
            ser_data.create(request, ser_data.validated_data)
            return Response("Your comment has been submitted successfully", status=status.HTTP_201_CREATED) 
        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)
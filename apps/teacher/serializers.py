from rest_framework import serializers
from .models import Teacher, TeacherStudentCumment
from apps.accounts.serializers import UserSerializer
from apps.course.serializers import LanguageSerializer

class TeacherSerializer(serializers.ModelSerializer):
    user = UserSerializer() #one to one
    language = LanguageSerializer(many=True)
    class Meta:
        model = Teacher
        fields = "__all__"


class TeacherStudentCummentSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer()
    commenting_user = UserSerializer()
    approving_user = UserSerializer()
    class Meta:
        model = TeacherStudentCumment
        fields = "__all__"
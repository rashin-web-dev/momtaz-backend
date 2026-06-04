from rest_framework import serializers
from .models import Student
from apps.education.serializers import TermSerializer
from apps.accounts.serializers import UserSerializer


class StudentSerializer(serializers.ModelSerializer):

    user = UserSerializer()
    term = TermSerializer()

    class Meta:
        model = Student
        fields = "__all__"

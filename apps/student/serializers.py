from rest_framework import serializers
from .models import Student
from apps.education.serializers import TermSerializer
from apps.accounts.serializers import UserSerializer
from apps.education.serializers import TermSerializer


class StudentSerializer(serializers.ModelSerializer):

    user = UserSerializer()
    term = TermSerializer()

    class Meta:
        model = Student
        fields = "__all__"

# class ScoresSerializer(serializers.ModelSerializer):
#     student = StudentSerializer()
#     term = TermSerializer()
#     class Meta:
#         model = Scores
#         fields = "__all__"
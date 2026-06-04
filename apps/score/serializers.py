from rest_framework import serializers
from .models import  Scores
from apps.student.serializers import StudentSerializer
from apps.education.serializers import TermSerializer


class ScoresSerializer(serializers.ModelSerializer):
    student = StudentSerializer()
    term = TermSerializer()
    class Meta:
        model = Scores
        fields = "__all__"
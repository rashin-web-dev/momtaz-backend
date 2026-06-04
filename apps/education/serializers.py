from rest_framework import serializers
from .models import Term, Cost
# from apps.calender.models import Date
from apps.course.serializers import CourseSerializer
from apps.teacher.serializers import TeacherSerializer
# from apps.main.serializers import BranchSerializer

# class PhoneNumberSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = PhoneNumber
#         fields = "__all__"


# class BranchSerializer(serializers.ModelSerializer):
#     branch_phone = PhoneNumberSerializer(many=True)
#     class Meta:
#         model = Branch
#         fields = "__all__"

class TermSerializer(serializers.ModelSerializer):
    course = CourseSerializer()
    # branch = BranchSerializer()
    teacher = TeacherSerializer()
    class Meta:
        model = Term
        fields = "__all__"

class CostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cost
        fields = "__all__"

# class DateSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Date
#         fields = "__all__"


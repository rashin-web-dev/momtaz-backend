from rest_framework import serializers
from .models import Branch, PhoneNumber


class PhoneNumberSerializer(serializers.ModelSerializer):
    class Meta:
        model = PhoneNumber
        fields = "__all__"


class BranchSerializer(serializers.ModelSerializer):
    branch_phone = PhoneNumberSerializer(many=True)
    class Meta:
        model = Branch
        fields = "__all__"
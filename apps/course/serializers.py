from rest_framework import serializers
from .models import Language, Book, Course


class LanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Language
        fields = "__all__"

class BookSerializer(serializers.ModelSerializer):
    language = LanguageSerializer()
    class Meta:
        model = Book
        fields = "__all__"

class CourseSerializer(serializers.ModelSerializer):
    language = LanguageSerializer()
    book = BookSerializer(many=True)  ############
    class Meta:
        model = Course
        fields = "__all__"
from rest_framework import serializers
from .models import MediaType, Video, Pictures


class MediaTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = MediaType
        fields = "__all__"


class VideoSerializer(serializers.ModelSerializer):
    media_type = MediaTypeSerializer()
    class Meta:
        model = Video
        fields = "__all__"

class PictureSerializer(serializers.ModelSerializer):
    media_type = MediaTypeSerializer()
    class Meta:
        model = Pictures
        fields = "__all__"
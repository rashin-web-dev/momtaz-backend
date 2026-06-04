from rest_framework import serializers
from .models import CustomUser
import utils
from djoser.serializers import UserCreateSerializer

from rest_framework_simplejwt.exceptions import InvalidToken



from django.conf import settings
from django.core.mail import send_mail
from http.client import HTTPException
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.views import TokenObtainPairView
import re

# def is_valid_mobile(string):
#     mobile_regex = "^09(1[0-9]|3[1-9])-?[0-9]{3}-?[0-9]{4}$"
#     if(re.search(mobile_regex, string)):
#         return True
#     return False

class MyTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Add custom claims
        token['name'] = user.name
        token['family'] = user.family
        token['rank'] = user.rank
        token['id'] = user.id
        if user.rank in ['Admin', 'Teacher']:
            raise InvalidToken('کاربر ادمین یا استاد از پنل مدیریت وارد شود')

        return token

class MyTokenObtainPairView(TokenObtainPairView):
    serializer_class= MyTokenObtainPairSerializer


# def sendEmail(subject, message, recipient_list):
#     email_from = settings.EMAIL_HOST_USER
#     try:

#         send_mail(subject, message, email_from, recipient_list)
#     except HTTPException as e:
#         print('There was an error sending an email: ', e) 


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = "__all__"

class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        exclude = ['mobile_number', 'password']

class ImgUserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['main_img']
    def validate_main_img(self, value):
        # Check if the uploaded file is an image file
        if not value.content_type.startswith('image'):
            raise serializers.ValidationError("فایل انتخاب شده تصویر نیست")

        # Check the size of the image file (example: limit size to 5MB)
        max_size = 5 * 1024 * 1024  # 5MB in bytes
        if value.size > max_size:
            raise serializers.ValidationError("سایز تصویر بیش از 5 مگابایت است")

        return value


class UserPasswordSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ('password',)
    


class UserCreateSerializer(UserCreateSerializer):
    class Meta(UserCreateSerializer.Meta):
        model = CustomUser
        fields = ('name', 'family', 'mobile_number', 'password', ) 
    def validate(self, data):
        customUsers = list(CustomUser.objects.values_list('mobile_number', flat=True))
        if data['mobile_number'] in customUsers:
            raise serializers.ValidationError("!کاربر با این شماره موبایل موجود نیست")  
        # elif is_valid_mobile(data['mobile_number']):
        #     raise serializers.ValidationError("شماره موبایل وارد شده صحیح نیست !")  
        return data
        
    def create(self,request, validated_data):
        active_code = utils.create_random_code(5)
        groups_data = validated_data.pop('groups', None)
        custom_user = super().create(validated_data)
        custom_user.active_code = active_code
        custom_user.rank = 'Student'
        if groups_data:
            custom_user.groups.set(groups_data)        
        custom_user.save()
        utils.send_sms(custom_user.mobile_number,active_code, 'verify')
        print(active_code)
        request.session['active_code'] = str(active_code)
        request.session['mobile_number'] = custom_user.mobile_number
        request.session['remember_password'] = False
        request.session.save()
        return custom_user
# ---------------------------------------------------------------------------------------------

class RememberPasswordSerializer(serializers.Serializer):
    mobile_number = serializers.CharField(max_length=11)


    def validate(self, data):
        customUsers = list(CustomUser.objects.values_list('mobile_number', flat=True))
        value = next(iter(data.values()))
        if value not in customUsers:
            raise serializers.ValidationError("!کاربر با این شماره موبایل موجود نیست")        
        return data
        
# ---------------------------------------------------------------------------------------------------


class UserLoginSerializer(serializers.Serializer):
    mobile_number = serializers.CharField()
    password = serializers.CharField()

# ---------------------------------------------------------------------------------------------------

class UserPanelCreateSerializer(UserCreateSerializer):
    class Meta(UserCreateSerializer.Meta):
        model = CustomUser
        fields = "__all__"
        
    def create(self,request, validated_data):
        active_code = utils.create_random_code(5)
        groups_data = validated_data.pop('groups', None)
        custom_user = super().create(validated_data)
        custom_user.active_code = active_code
        
        if groups_data:
            custom_user.groups.set(groups_data)
        
        custom_user.save()
        
        utils.send_sms(custom_user.mobile_number, active_code, 'verify')
        request.session['user_session'] = {
            'active_code': str(active_code),
            'mobile_number': custom_user.mobile_number,
            'remember_password': False
        }
        
        return custom_user


class UserVerifySerializer(serializers.Serializer):
    active_code = serializers.CharField()


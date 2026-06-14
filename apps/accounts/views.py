from .models import CustomUser
import utils
from django.contrib.auth import authenticate, login, logout
from datetime import datetime
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import ImgUserUpdateSerializer, UserCreateSerializer, UserLoginSerializer, UserVerifySerializer,RememberPasswordSerializer, UserSerializer, UserPasswordSerializer, UserUpdateSerializer
from django.forms.models import model_to_dict
# from apps.foods.Serializers import FoodOrderSerializer
# from apps.rooms.Serializers import RoomReservationGetSerializer
# from apps.foods.models import FoodOrder
# from apps.rooms.models import RoomReservation
from rest_framework.decorators import api_view
from rest_framework.authentication import SessionAuthentication
from apps.student.models import Student
from apps.student.serializers import StudentSerializer
from apps.score.serializers import ScoresSerializer
from apps.score.models import Scores
# from utils import FileUpload

from django.http import JsonResponse
from django.db import connection
from django.conf import settings


def health(request):
    
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT NOW();")
            db_time = cursor.fetchone()[0]

        return JsonResponse({
            "status": "healthy",
            "database": "ok",
            "db_time": str(db_time),
            "debug": settings.DEBUG,
            "time": datetime.utcnow().isoformat()
        })

    except Exception as e:
        return JsonResponse({
            "status": "unhealthy",
            "error": str(e)
        }, status=500)








from django.conf import settings
# from django.core.mail import send_mail
from http.client import HTTPException
from django.forms.models import model_to_dict

# def sendEmail(subject, message, recipient_list):
#     email_from = settings.EMAIL_HOST_USER
#     try:
#         send_mail(subject, message, email_from, recipient_list)
#     except HTTPException as e:
#         print('There was an error sending an email: ', e) 








class RegisterUserAPI(APIView):
    def post(self, request):
        ser_data = UserCreateSerializer(data=request.POST)
        if ser_data.is_valid():
            # print(ser_data.validated_data)
            ser_data.create(request, ser_data.validated_data) 
            return Response('Your information has been saved, please enter the activation code', status=status.HTTP_201_CREATED) 
        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

# ******************************************************************************************************
class VerifyAPI(APIView):
    def post(self, request):
        serializer = UserVerifySerializer(data=request.data)
        if serializer.is_valid():
            active_code = serializer.validated_data.get('active_code')
            try:
                user = CustomUser.objects.get(active_code=active_code)

                if user.active_code == active_code:
                    user.is_active = True
                    user.active_code = utils.create_random_code(5)
                    user.save()
                    return Response({"remember": True, "user":user.id}, status=status.HTTP_201_CREATED)
                    
                return Response("Code is incorrect", status=status.HTTP_400_BAD_REQUEST)
                
            except CustomUser.DoesNotExist:
                return Response({"error": "Invalid code entered"}, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)




# class VerifyAPI(APIView):
#     authentication_class = (SessionAuthentication)
#     def post(self, request):
#         request.session['web'] = "rashin"
#         ser_data = UserVerifySerializer(data=request.POST)

#         if ser_data.is_valid():
#             if 'user_session' in request.session:
#                 print('yes')
#                 user_session = request.session['active_code']
#                 print(user_session)
#                 # if ser_data.data['active_code'] == user_session['active_code']:
#                 #     user = CustomUser.objects.get(mobile_number=user_session['mobile_number'])
#                 #     if user_session['remember_password'] == False:
#                 #         user.is_active = True
#                 #         user.active_code = utils.create_random_code(5)
#                 #         user.save()
#                 #         user = authenticate(username=user.mobile_number, password=user.password)
#                 #         login(request, user)
#                 #         return Response("Registration completed successfully", status=status.HTTP_201_CREATED)
#                 #     return Response("", status=status.HTTP_201_CREATED)
#                 # return Response("Code is incorrect", status=status.HTTP_400_BAD_REQUEST)
#             else:
#                 print("no session")

#                 return Response("user_session not found in session", status=status.HTTP_400_BAD_REQUEST)
#         else:
#             print("Invalid serializer data")
#             return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

# ******************************************************************************************************
#---------------------------------------------------------------------------------------------


# ----------------------------------------------------------------------------
@api_view(['PUT'])
def UpdateUserAPI(request, id):
    try:
        User = CustomUser.objects.get(id=id)
    except CustomUser.DoesNotExist:
        return Response({"message": 'User not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    ser_data = UserUpdateSerializer(User, data=request.data)
    if ser_data.is_valid():
        ser_data.save()
        return Response({"message": 'Your information has been updated successfully', "status": status.HTTP_200_OK,"user": ser_data.data}, status=status.HTTP_200_OK)
    return Response({"message": ser_data.errors, "status": status.HTTP_400_BAD_REQUEST}, status=status.HTTP_400_BAD_REQUEST)






@api_view(['PUT'])
def UpdateUserImgAPI(request, id):
    try:
        user = CustomUser.objects.get(id=id)
    except CustomUser.DoesNotExist:
        return Response({"message": 'User not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    # print(request)
    # print(request.data)
    # print(request.FILES)
    
    ser_data = ImgUserUpdateSerializer(user, data=request.data)
    
    
    # print(ser_data)
    if ser_data.is_valid():
        if 'main_img' in request.FILES:
            user.main_img = request.FILES['main_img']
            user.save()
            return Response({"message": 'Profile picture updated successfully'}, status=status.HTTP_200_OK)
    
    return Response({"message": 'Invalid data provided', "errors": ser_data.errors}, status=status.HTTP_400_BAD_REQUEST)
# ******************************************************************************************************
@api_view(['PUT'])
def ChangePasswordAPI( request, id):
    try:
        user = CustomUser.objects.get(id=id)
    except CustomUser.DoesNotExist:
        return Response({"message": 'User not found!', "status": status.HTTP_404_NOT_FOUND}, status=status.HTTP_404_NOT_FOUND)
    ser_data = UserPasswordSerializer(data=request.data)

    if ser_data.is_valid():
        user.set_password(ser_data.data['password'])
        user.active_code = utils.create_random_code(5)
        user.save()
        return Response("Password changed successfully", status=status.HTTP_201_CREATED) 
    return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)

# ******************************************************************************************************
class RememberPasswordAPI(APIView):
    def post(self, request):
        ser_data = RememberPasswordSerializer(data=request.POST)
        # print(ser_data)
        if ser_data.is_valid():
            # print(ser_data.validated_data)
            user = CustomUser.objects.get(mobile_number=ser_data.validated_data['mobile_number'])
            active_code = utils.create_random_code(5)
            user.active_code = active_code
            user.save()
            utils.send_sms(user.mobile_number,active_code, 'verify')

            # # sendEmail('Active Code', str(active_code), [user.email, ])

            return Response({"message": "Verification code sent", "status": status.HTTP_201_CREATED, 
            'active_code': str(active_code),
            'mobile_number': user.mobile_number,
            'remember_password': True,
            'user_id':user.id
            }, status=status.HTTP_201_CREATED)


        return Response(ser_data.errors, status=status.HTTP_400_BAD_REQUEST)


# ******************************************************************************************************
class Panel(APIView):
    def get(self, request, id):
        user = CustomUser.objects.get(id=id)
        student = Student.objects.filter(user_id=user.id)
        
        user_ser_data = UserSerializer(instance=user)
        student_ser_data = StudentSerializer(instance=student, many=True)  # Add 'many=True' here
        
        context = {
            'User': user_ser_data.data,
            'Student': student_ser_data.data
        }

        return Response(data=context)

class ScoreAPI(APIView):
    def get(self, request, id):
        user = CustomUser.objects.get(id=id)
        students = Student.objects.filter(user_id=user.id)
        
        student_scores = []
        for student in students:
            scores = Scores.objects.filter(student_id=student.id)
            for score in scores:
                score_ser_data = ScoresSerializer(instance=score)
                student_scores.append(score_ser_data.data)
        
        context = {
            'Scores': student_scores
        }

        return Response(data=context)

# class UserCartAPI(APIView):
#     def get(self, request,id):
#         User = CustomUser.objects.get(id=id)
#         orders = FoodOrder.objects.filter(Client=id)
#         reservations = RoomReservation.objects.filter( reservatore=id)
#         reservations_ser_data = RoomReservationGetSerializer(instance=reservations, many=True )
#         order_ser_data = FoodOrderSerializer(instance=orders, many=True)
#         User_ser_data = UserSerializer(instance=User)
#         order_data_list = list(order_ser_data.data)
#         reserv_data_list = list(reservations_ser_data.data)


#         for order in order_data_list:
#             numbers = order['foods_number']
#             price = order['food']['price']
#             total_price = numbers * price
#             order['total_price'] = total_price

#         for reserv in reserv_data_list:
#             add_percentage = reserv['room']['add_percentage']
#             main_capacity = reserv['room']['main_capacity']
#             # addition_capacity = reserv['room']['addition_capacity']
#             persons_number = reserv['persons_number']

#             room_price = reserv['room']['price']
#             entry_date_str = reserv['entry_date']
#             exit_date_str = reserv['exit_date']
#             entry_date = datetime.strptime(entry_date_str, '%Y-%m-%d').date()
#             exit_date = datetime.strptime(exit_date_str, '%Y-%m-%d').date()
#             days = (exit_date - entry_date).days
#             if datetime.now().day > entry_date.day:
#                 reserv['expire'] = True
#             else:
#                 reserv['expire'] = False
                
#             if persons_number > main_capacity:
#                 add_person = persons_number - main_capacity
#                 add_persentage_price = add_person*add_percentage
#                 room_add_price = room_price + ((room_price*add_persentage_price)/100 )
#                 # For each additional person, daily capacity percentage increases
#                 total_price = room_add_price * days
#             else:
#                 total_price = room_price * days

#             reserv['total_price'] = total_price
#             reserv['days'] = days
    
#         context={
#             'orders': order_ser_data.data,
#             'reservations': reservations_ser_data.data,
#             'User': User_ser_data.data
#         }

#         return Response(data=context)






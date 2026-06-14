from django.urls import path
from . import views
from apps.accounts.views import health

# from rest_framework_swagger.views import get_swagger_view

# schema_view = get_swagger_view(title='Pastebin API')




app_name='accounts'
urlpatterns = [
    path('register/',views.RegisterUserAPI.as_view(),name='register'),
    path('health/',health,name='health'),

    # path('swagger/', schema_view, name='swagger'),

    path('update-user/<int:id>/',views.UpdateUserAPI,name='update-user'),
    path('update-user-profile/<int:id>/',views.UpdateUserImgAPI,name='update-user-profile'),
    # path('Login_user/',views.LoginUserAPI.as_view(),name='Login_user'),
    # path('logout-user/',views.LogoutUserAPI.as_view(),name='logout-user'),
    path('verify/',views.VerifyAPI.as_view(),name='verify'),
    path('panel/<int:id>',views.Panel.as_view(),name='panel'),
    path('score/<int:id>',views.ScoreAPI.as_view(),name='score'),
    path('remember-password/',views.RememberPasswordAPI.as_view(),name='remember-password'),
    path('change-password/<int:id>',views.ChangePasswordAPI,name='change-password'),
    

]
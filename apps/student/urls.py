from django.urls import path, re_path
from . import views
# from django.conf.urls import url
app_name = 'student_app'

urlpatterns = [
    # path('customerView', views.ApplyView.as_view(), name='applyView'),
    # path('send_messages/<str:mobile_numbers>', views.SchoolMessageView.as_view(), name='send_messages'),
    # re_path(r'send_messages/(?:{\'mobile_numbers\': (\[.+\])}/)?$', views.SchoolMessageView.as_view(), name='send_messages'),
    path('send-messages/<str:mobile_numbers>', views.SchoolMessageView.as_view(), name='send_messages'),
    
    # re_path(r'send_messages/(?:{mobile_numbers[a-z0-9]+)$', views.SchoolMessageView.as_view(), name='send_messages'),
    # path('<int:id>/generatePDF/', views.generatePDF, name='generatePDF'),
    

]

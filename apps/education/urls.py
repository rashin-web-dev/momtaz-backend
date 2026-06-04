from django.urls import path

from apps.main.views import BranchView
    
app_name = 'education_app'
urlpatterns = [
    path('branch/',BranchView.as_view(),name='branch'),

]
from django.urls import path
from django.contrib.sitemaps.views import sitemap
from .models import Teacher
from django.contrib.sitemaps import GenericSitemap
from . import views


# from apps.sitemap import TeacherSitemap

# info_dict = {
#     "queryset": Teacher.objects.all(),
#     "date_field": "update_date",
# } 


# sitemaps = {
#     'teachers':TeacherSitemap
# }
        
app_name = 'teachers_app'
urlpatterns = [
    path('teachers/', views.TeachersView.as_view(), name='teachers'),
    path('comment/<slug:slug>', views.CommentView.as_view(), name='comment'),   
    path('teacher-detail/<slug:slug>',views.TeacherDetailView.as_view(),name='teacher_detail'),
    # path('sitemap.xml',sitemap,{'sitemaps':sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    # path(
    #     "sitemap.xml",
    #     sitemap,
    #     {"sitemaps": {"teachers": GenericSitemap(info_dict, priority=0.6)}},
    #     name="django.contrib.sitemaps.views.sitemap",
    # ),
    
]
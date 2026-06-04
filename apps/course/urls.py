from django.urls import path
from . import views
    
app_name = 'courses_app'
urlpatterns = [
    path('courses/', views.CourseView.as_view(), name='courses'),
    # path('new-courses/', views.NewCourses, name='new_courses'),
    # path('popular-courses/', views.PopularCourses, name='popular_courses'),
    path('course-detail/<str:slug>',views.CourseDetailView.as_view(),name='course_detail'),

]
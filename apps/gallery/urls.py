from django.urls import path
from . import views

app_name='gallery_app'
urlpatterns = [
    path('videos/',views.VideosView.as_view(),name='videos'),
    path('picture/',views.PicturesView.as_view(),name='picture'),

    # path('schooll-videos/',views.SchoolVideosView.as_view(),name='schooll_videos'),
    # path('advansed-videos/',views.AdvensedStudentsVideosView.as_view(),name='advansed_videos'),
    # path('advansed-videos_slider/',views.AdvensedSlider,name='advansed_videos_slider'),

]
from django.contrib import admin
from django.urls import path, include
from apps.sitemap import TeacherSitemap
from apps.sitemap import CourseSitemap
from django.contrib.sitemaps.views import sitemap
from django.views.generic.base import TemplateView
from apps.accounts.serializers import MyTokenObtainPairView
from rest_framework_simplejwt.views import (
    TokenRefreshView,
    # TokenObtainPairView
)
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi


schema_view = get_schema_view(
    openapi.Info(
        title="momtaz API",
        default_version="v1",
        # description="Test description",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="latifyrashin@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


sitemaps = {
    "courses": CourseSitemap,
    "teachers": TeacherSitemap,
}
urlpatterns = [
    path("admin/", admin.site.urls),
    path("rest/", include("rest_framework.urls")),  # login
    # path('auth/', include('djoser.urls')),
    # path('auth/', include('djoser.urls.authtoken')),
    path("api/token/", MyTokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    # path('captcha/',include("captcha.urls")),
    path("accounts/", include("apps.accounts.urls", namespace="accounts")),
    path('',include('apps.main.urls', namespace='main')),
    path("teacher/", include("apps.teacher.urls", namespace="teachers_app")),
    path("course/", include("apps.course.urls", namespace="courses_app")),
    path("education/", include("apps.education.urls", namespace="education_app")),
    path("gallery/", include("apps.gallery.urls", namespace="gallery_app")),
    # path('',include('apps.student.urls', namespace='student_app')),
    # path('',include('apps.search.urls', namespace='search_app')),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
    path(
        "robots.txt",
        TemplateView.as_view(template_name="robots.txt", content_type="text/plain"),
    ),
    path(
        "swagger<format>/", schema_view.without_ui(cache_timeout=0), name="schema-json"
    ),
    path(
        "swagger/",
        schema_view.with_ui("swagger", cache_timeout=0),
        name="schema-swagger-ui",
    ),
    path("redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="schema-redoc"),
]

admin.site.site_header = "Momtaz Academy Management Panel"
admin.site.index_title = "Welcome to Admin Panel"


# handler403 = 'apps.main.views.error_403'

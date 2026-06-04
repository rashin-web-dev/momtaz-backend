from django.contrib.sitemaps import Sitemap
# from django.contrib.sitemaps import GenericSitemap
from apps.course.models import Course
from apps.teacher.models import Teacher
from django.contrib.sites.models import Site

class CourseSitemap(Sitemap):
    changefreq = "never"
    priority = 0.9

    
    def get_urls(self, site=None, **kwargs):
        site = Site(domain='www.momtaz-academy.ir', name='www.momtaz-academy.ir')
        return super(CourseSitemap, self).get_urls(site=site, **kwargs)
    
    def items(self):
        return Course.objects.filter(is_active=True) 
    
    def lastmod(self, obj):
        return obj.update_date
    
    
class TeacherSitemap(Sitemap):
    changefreq = "never"
    priority = 0.5

    
    def get_urls(self, site=None, **kwargs):
        site = Site(domain='www.momtaz-academy.ir', name='www.momtaz-academy.ir')
        return super(TeacherSitemap, self).get_urls(site=site, **kwargs)
    
    def items(self):
        return Teacher.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.update_date


# teachers_sitemap = {
#     'queryset': Teacher.objects.filter(is_active=True).order_by('-update_date'),
#     'site' : Site(domain='www.momtaz-academy.ir', name='www.momtaz-academy.ir'),
#     'date_field': 'updated_at',
# }

# courses_sitemap = {
#     'queryset': Course.objects.filter(is_active=True).order_by('-update_date'),
#     'site' : Site(domain='www.momtaz-academy.ir', name='www.momtaz-academy.ir'),
#     'date_field': 'updated_at',
# }

# sitemaps = {
#     'teachers': GenericSitemap(teachers_sitemap, priority=0.5),
#     'courses': GenericSitemap(courses_sitemap, priority=0.5),
# }
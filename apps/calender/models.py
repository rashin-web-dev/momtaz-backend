from django.db import models
from django_jalali.db import models as jmodels
from apps.education.models import Term
from multiselectfield import MultiSelectField






#=======================================================================================================================================

WEEK_DAYS = [
        ('شنبه', 'شنبه'),
        ('یکشنبه', 'یکشنبه'),
        ('دوشنبه', 'دوشنبه'),
        ('سه شنبه', 'سه شنبه'),
        ('چهارشنبه', 'چهارشنبه'),
        ('پنج شنبه', 'پنج شنبه'),
        ('جمعه', 'جمعه')
] 
    
    
class Date(models.Model):
    term = models.OneToOneField(Term, on_delete=models.CASCADE, null=True, verbose_name='اطلاعات کلی ترم', unique=True, related_name='date_term')     
    week_days = MultiSelectField(max_length=50, verbose_name='روزهای برگزاری', choices=WEEK_DAYS, null=True)    
    start_date = jmodels.jDateField(verbose_name='تاریخ شروع', blank=True, null=True, help_text='فرمت: 07-04-1402')
    register_date = jmodels.jDateField(verbose_name='تاریخ اضافه کردن تقویم',auto_now_add=True)
    update_date = jmodels.jDateField(verbose_name='تاریخ آخرین ویرایش تقویم', auto_now=True, null=True, blank=True)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    
    
    

    def __str__(self):
        return f'{self.week_days}'

    


    class Meta:
        verbose_name = 'تاریخ'
        verbose_name_plural = 'تاریخ ها' 
        
        

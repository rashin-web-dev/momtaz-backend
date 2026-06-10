from django.db import models
from django_jalali.db import models as jmodels
from apps.education.models import Term
from multiselectfield import MultiSelectField





#=======================================================================================================================================

WEEK_DAYS = [
        ('Saturday', 'Saturday'),
        ('Sunday', 'Sunday'),
        ('Monday', 'Monday'),
        ('Tuesday', 'Tuesday'),
        ('Wednesday', 'Wednesday'),
        ('Thursday', 'Thursday'),
        ('Friday', 'Friday'),
]  
    
class Date(models.Model):
    term = models.OneToOneField(Term, on_delete=models.CASCADE, null=True, verbose_name='Term Information', unique=True, related_name='date_term')      
    week_days = MultiSelectField(max_length=50, verbose_name='Days of Week', choices=WEEK_DAYS, null=True)    
    start_date = jmodels.jDateField(verbose_name='Start Date', blank=True, null=True, help_text='Format: YYYY-MM-DD')
    register_date = jmodels.jDateField(verbose_name='Registration Date',auto_now_add=True)
    update_date = jmodels.jDateField(verbose_name='Last Updated', auto_now=True, null=True, blank=True)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    

    def __str__(self):
        return f'{self.week_days}'

    

    class Meta:
        verbose_name = 'Schedule'
        verbose_name_plural = 'Schedules'
        
        

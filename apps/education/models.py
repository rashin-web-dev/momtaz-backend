from django.db import models
from django_jalali.db import models as jmodels
import jdatetime
from apps.main.models import Branch
from apps.teacher.models import Teacher
from apps.course.models import Course
from datetime import datetime    

CONVERSIONS = [
    ('registering', 'Open Registration'),
    ('performing', 'In Progress'),
    ('canceled', 'Canceled'),
    ('finished', 'Completed'),
] 

class Term(models.Model):  
    course = models.ForeignKey(Course,  verbose_name='Course', on_delete=models.CASCADE, related_name='terms_of_course')
    book_ed = models.PositiveIntegerField(verbose_name='Book Edition') 
    meeting_ed = models.PositiveIntegerField(verbose_name='Term Number') 
    term_condition = models.CharField(max_length=14, choices=CONVERSIONS, verbose_name='Term Status')
    end_date = jmodels.jDateField(verbose_name='End Date', null=True, blank=True, editable= False)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, verbose_name='Instructor')
    register_date = jmodels.jDateField(verbose_name='Registration Date ',auto_now_add=True)
    publish_date = jmodels.jDateField(verbose_name='Term Publish Date', default=jdatetime.date.today(), null=True, blank=True, help_text='Format: YYYY-MM-DD' )
    update_date = jmodels.jDateField(verbose_name='Last Updated', auto_now=True, null=True, blank=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, verbose_name='Branch')
    term_parent = models.ForeignKey('Term', on_delete=models.CASCADE, null=True, blank=True, verbose_name='Parent Term', related_name='term_child')

    

    
    # To auto-set end date when term is completed
    def get_end_date(self):
        print(self.term_condition) 
        if self.term_condition == 'finished':   
            result = jdatetime.datetime.now().strftime("%Y-%m-%d")
            return result
        else:
            result = None
            return result
        
    def get_value(key):
        for item in CONVERSIONS:
            if item[0] == key:
                return item[1]
    def __str__(self):    
        return f"( {self.course.course_name} - Book {self.book_ed} - Term {self.meeting_ed} - {self.teacher.user.name} {self.teacher.user.family} )" + Term.get_value(self.term_condition) 
    
    def save(self, *args, **kwargs):        
        self.end_date = self.get_end_date()
        super(Term, self).save(*args, **kwargs)
    
    class Meta:
        verbose_name = 'Term'
        verbose_name_plural = 'Terms'

#=======================================================================================================================================

class Cost(models.Model):
    term = models.OneToOneField(Term, on_delete=models.CASCADE,primary_key=True, verbose_name='Term', related_name='cost_of_term')
    meeting_number = models.PositiveIntegerField(verbose_name='Number of Sessions')
    start_time = models.TimeField(verbose_name='Start Time')
    end_time = models.TimeField(verbose_name='End Time')
    meeting_price = models.FloatField(verbose_name='Price per Hour')
    total_term_price = models.BigIntegerField(verbose_name='Total Term Cost', null=True, blank=True, editable=False)
    register_date = jmodels.jDateField(verbose_name='Registration Date',auto_now_add=True)
    update_date = jmodels.jDateField(verbose_name='Last Updated', auto_now=True, null=True, blank=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True, verbose_name='Branch', editable=False)
    course = models.ForeignKey(Course,  verbose_name='Course', on_delete=models.CASCADE, blank=True, null=True, editable=False)
    
    

    def get_total_term_price(self):  # Calculate final cost
        end= self.end_time.strftime('%H:%M')
        start= self.start_time.strftime('%H:%M')
        time1 = datetime.strptime(start,'%H:%M')
        time2 = datetime.strptime(end,'%H:%M')
        past_minutes = (time2-time1).total_seconds()/60
        result = ((past_minutes*self.meeting_price)/60)*self.meeting_number
        return result
    
    def get_branch(self):
            result = self.term.branch
            return result

    def get_course(self):
            result = self.term.course
            return result
        
    def save(self, *args, **kwargs):
        self.total_term_price = self.get_total_term_price()
        self.branch = self.get_branch()
        self.course = self.get_course()
        super(Cost, self).save(*args, **kwargs)
        

    def __str__(self):
        
        return f'{self.meeting_price}'
    
    class Meta:
        verbose_name = 'Cost'
        verbose_name_plural = 'Cost List'


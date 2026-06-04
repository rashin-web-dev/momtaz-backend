from django.db import models
from django_jalali.db import models as jmodels
import jdatetime
from apps.main.models import Branch
from apps.teacher.models import Teacher
from apps.course.models import Course
from datetime import datetime   

        
CONDITIONS = [
        ('registering', 'درحال ثبت نام'),
        ('performing', 'درحال برگزاری'),
        ('canceled', 'لغوشده'),
        ('finished', 'پایان یافته'),
    ] 
    
class Term(models.Model):  
    course = models.ForeignKey(Course,  verbose_name='دوره', on_delete=models.CASCADE, related_name='terms_of_course')
    book_ed = models.PositiveIntegerField(verbose_name='کتاب چندم') 
    meeting_ed = models.PositiveIntegerField(verbose_name='ترم چندم') 
    term_condition = models.CharField(max_length=14, choices=CONDITIONS, verbose_name='وضعیت ترم')
    end_date = jmodels.jDateField(verbose_name='تاریخ پایان', null=True, blank=True, editable= False)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, verbose_name='معلم')
    register_date = jmodels.jDateField(verbose_name='تاریخ اضافه کردن ترم ',auto_now_add=True)
    publish_date = jmodels.jDateField(verbose_name='تاریخ انتشارترم', default=jdatetime.date.today(), null=True, blank=True, help_text='فرمت: 07-04-1402' )
    update_date = jmodels.jDateField(verbose_name='تاریخ آخرین ویرایش ترم', auto_now=True, null=True, blank=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, verbose_name='شعبه')
    term_parent = models.ForeignKey('Term', on_delete=models.CASCADE, null=True, blank=True, verbose_name='ترم والد', related_name='term_child')


    
    
    
    # برای ست کردن اتوماتیک تاریخ پایان دوره که البته باید یکم اصلاح شه
    def get_end_date(self):
        print(self.term_condition) 
        if self.term_condition == 'finished':   
            result = jdatetime.datetime.now().strftime("%Y-%m-%d")
            return result
        else:
            result = None
            return result
        
    def get_value(key):
        for item in CONDITIONS:
            if item[0] == key:
                return item[1]
    def __str__(self):    
        # date_list_str = ", ".join([date for date in self.date_term.week_days])                   
        # return "( "+self.course.course_name +"-"+ "ترم"+str(self.meeting_ed)+"-"+ str(self.teacher.user.name)+" "+str(self.teacher.user.family)+" )" + Term.get_value(self.term_condition) + " - " + date_list_str
        return "( "+self.course.course_name +"-"+ "کتاب"+str(self.book_ed)+"-"+ "ترم"+str(self.meeting_ed)+"-"+ str(self.teacher.user.name)+" "+str(self.teacher.user.family)+" )" + Term.get_value(self.term_condition) 
    
    def save(self, *args, **kwargs):       
        self.end_date = self.get_end_date()
        super(Term, self).save(*args, **kwargs)
    
    class Meta:
        verbose_name = 'ترم'
        verbose_name_plural = 'مجموعه ترم ها'

#=======================================================================================================================================

class Cost(models.Model):
    term = models.OneToOneField(Term, on_delete=models.CASCADE,primary_key=True, verbose_name='ترم', related_name='cost_of_term')
    meeting_number = models.PositiveIntegerField(verbose_name='چند جلسه')#boalean
    start_time = models.TimeField(verbose_name='ساعت شروع جلسه')
    end_time = models.TimeField(verbose_name='ساعت پایان جلسه')
    meeting_price = models.FloatField(verbose_name='هزینه هر ساعت')
    total_term_price = models.BigIntegerField(verbose_name='هزینه کلی ترم', null=True, blank=True, editable=False)#اینجا باید حساب شه 
    register_date = jmodels.jDateField(verbose_name='تاریخ اضافه کردن هزینه',auto_now_add=True)
    update_date = jmodels.jDateField(verbose_name='تاریخ آخرین ویرایش هزینه', auto_now=True, null=True, blank=True)
    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, null=True, blank=True, verbose_name='شعبه', editable=False)
    course = models.ForeignKey(Course,  verbose_name='دوره', on_delete=models.CASCADE, blank=True, null=True, editable=False)
    
    
    
    def get_total_term_price(self):  # محاسبه هزینه نهایی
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
        verbose_name = 'هزینه'
        verbose_name_plural = 'لیست هزینه ها'

#=======================================================================================================================================




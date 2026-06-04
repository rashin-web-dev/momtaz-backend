from django.db import models
from apps.education.models import  Term 
# from apps.main.models import Branch
from apps.accounts.models import CustomUser
from django_jalali.db import models as jmodels  


#=======================================================================================================================================
class Student(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, verbose_name='نام دانش آموز', related_name='student_user' )
    placement = models.BooleanField(default=False, verbose_name='وضعیت تعیین سطح')
    term = models.ForeignKey(Term, on_delete=models.CASCADE,  verbose_name='ترم', related_name='calc_term' )
    cost = models.IntegerField(  null=True, verbose_name=' هزینه کل', editable=False , default=0)
    price_paid = models.IntegerField(verbose_name='هزینه پرداخت شده', default=0)
    remaining_cost = models.IntegerField(verbose_name='هزینه باقی مانده',  editable=False, default=0)
    # branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='شعبه', editable=False, default=0)
    score_active = models.BooleanField(default=False, verbose_name='وضعیت نمایش نمره پایانی')
    # publish_score_date = jmodels.jDateField(verbose_name='تاریخ انتشارکارنامه', null=True, blank=True , editable=False )

    # def get_branch(self):
    #     result = self.term.branch
    #     return result
    
    
    def get_cost(self):
            try:
                result = self.term.cost_of_term.total_term_price
                return result
            except:
                return 0

    
    def get_remaining_cost(self):
        try:
            result = self.term.cost_of_term.total_term_price - self.price_paid
            return result
        except:
            return 0
    
    def __str__(self):
        return f'{self.user}'
    
    def save(self, *args, **kwargs):
        self.cost = self.get_cost()
        self.remaining_cost = self.get_remaining_cost()
        # self.branch = self.get_branch() 
        super(Student, self).save(*args, **kwargs)
        
    
    class Meta:
        verbose_name = 'دانش آموز'
        verbose_name_plural = 'دانش آموزان'
        unique_together = ('user', 'term',)
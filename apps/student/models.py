from django.db import models
from apps.education.models import  Term 
from apps.accounts.models import CustomUser
from django_jalali.db import models as jmodels  


#=======================================================================================================================================
class Student(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, verbose_name='Student', related_name='student_user' )
    placement = models.BooleanField(default=False, verbose_name='Level Assessment Status')
    term = models.ForeignKey(Term, on_delete=models.CASCADE,  verbose_name='Term', related_name='calc_term' )
    cost = models.IntegerField(  null=True, verbose_name='Total Cost', editable=False , default=0)
    price_paid = models.IntegerField(verbose_name='Amount Paid', default=0)
    remaining_cost = models.IntegerField(verbose_name='Remaining Balance',  editable=False, default=0)
    score_active = models.BooleanField(default=False, verbose_name='Show Final Score')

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
        super(Student, self).save(*args, **kwargs)
        

    class Meta:
        verbose_name = 'Student'
        verbose_name_plural = 'Students'
        unique_together = ('user', 'term',)
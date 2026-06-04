from django.db import models
from apps.student.models import Student
from django.core.validators import MaxValueValidator, MinValueValidator 
from django.core.exceptions import ObjectDoesNotExist
from apps.education.models import  Term 




class Scores(models.Model):
    student = models.OneToOneField(Student,primary_key=True, on_delete=models.CASCADE,default=1, related_name='score_student')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, null=True, blank=True, editable=False,  verbose_name='ترم', related_name='score_term' )
    speaking = models.IntegerField( verbose_name='مکالمه', help_text='12 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(12, message='این نمره نمی تواند بالاتر از 12 باشد')])
    listening = models.IntegerField( verbose_name='شنیداری', help_text='6 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(6, message='این نمره نمی تواند بالاتر از 6 باشد')])
    reading = models.IntegerField( verbose_name='خواندن', help_text='6 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(6, message='این نمره نمی تواند بالاتر از 6 باشد')])
    video = models.IntegerField( verbose_name='ویدیو', help_text='4 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(4, message='این نمره نمی تواند بالاتر از 4 باشد')])
    workbook = models.IntegerField( verbose_name='کتاب کار', help_text='6 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(6, message='این نمره نمی تواند بالاتر از 6 باشد')])
    presence = models.IntegerField( verbose_name='حضور', help_text='6 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(6, message='این نمره نمی تواند بالاتر از 6 باشد')])
    speaking_exam = models.IntegerField( verbose_name='مکالمه(آزمون)', help_text='20 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(20, message='این نمره نمی تواند بالاتر از 20 باشد')])
    writing_exam = models.IntegerField( verbose_name='نوشتن(آزمون)', help_text='40 امتیاز', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='نمره نمی تواند کم تر ار صفرباشد'), MaxValueValidator(40, message='این نمره نمی تواند بالاتر از 40 باشد')])
    finall_score = models.CharField(max_length=14 , null=True, verbose_name='نمره', editable=False , default=0) 
    acceptance = models.BooleanField(null=True, verbose_name='وضعیت قبولی', editable=False , default=False)

    def get_finall_score(self):
        try:
            self.classActivity_sum = self.speaking + self.listening + self.reading +\
            self.video + self.workbook + self.presence
            self.finalExam_sum = self.speaking_exam + self.writing_exam
            
            result = self.classActivity_sum + self.finalExam_sum
            print(result)
            return str(result)               
        except ObjectDoesNotExist:           
            result = f'نامشخص'
            return result

    def get_term(self):
        result = self.student.term
        return result

    def save(self):
        self.finall_score = self.get_finall_score() 
        self.term = self.get_term()
        if int(self.finall_score) >= 70:
            self.acceptance = True
        else:
            self.acceptance = False
        
        return super(Scores, self).save()
    
    def __str__(self) :
        return f'{self.finall_score}'

    class Meta:
        verbose_name = 'نمره'
        verbose_name_plural = 'نمره ها'

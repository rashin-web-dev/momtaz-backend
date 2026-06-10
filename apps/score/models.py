from django.db import models
from apps.student.models import Student
from django.core.validators import MaxValueValidator, MinValueValidator 
from django.core.exceptions import ObjectDoesNotExist
from apps.education.models import  Term 



class Scores(models.Model):
    student = models.OneToOneField(Student,primary_key=True, on_delete=models.CASCADE,default=1, related_name='score_student')
    term = models.ForeignKey(Term, on_delete=models.CASCADE, null=True, blank=True, editable=False,  verbose_name='Term', related_name='score_term' )
    speaking = models.IntegerField( verbose_name='Speaking', help_text='12 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(12, message='Score cannot exceed 12')])
    listening = models.IntegerField( verbose_name='Listening', help_text='6 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(6, message='Score cannot exceed 6')])
    reading = models.IntegerField( verbose_name='Reading', help_text='6 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(6, message='Score cannot exceed 6')])
    video = models.IntegerField( verbose_name='Video', help_text='4 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(4, message='Score cannot exceed 4')])
    workbook = models.IntegerField( verbose_name='Workbook', help_text='6 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(6, message='Score cannot exceed 6')])
    presence = models.IntegerField( verbose_name='Attendance', help_text='6 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(6, message='Score cannot exceed 6')])
    speaking_exam = models.IntegerField( verbose_name='Speaking (Exam)', help_text='20 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(20, message='Score cannot exceed 20')])
    writing_exam = models.IntegerField( verbose_name='Writing (Exam)', help_text='40 points', null=True, blank=True, default=0, validators=[MinValueValidator(0,message='Score cannot be less than zero'), MaxValueValidator(40, message='Score cannot exceed 40')])
    finall_score = models.CharField(max_length=14 , null=True, verbose_name='Final Score', editable=False , default=0) 
    acceptance = models.BooleanField(null=True, verbose_name='Pass Status', editable=False , default=False)

    def get_finall_score(self):
        try:
            self.classActivity_sum = self.speaking + self.listening + self.reading +\
            self.video + self.workbook + self.presence
            self.finalExam_sum = self.speaking_exam + self.writing_exam
            
            result = self.classActivity_sum + self.finalExam_sum
            print(result)
            return str(result)                
        except ObjectDoesNotExist:            
            result = 'Unknown'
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
        verbose_name = 'Score'
        verbose_name_plural = 'Scores'

from django.db import models
from django_jalali.db import models as jmodels
from django.urls import reverse

from django.template.defaultfilters import truncatechars
from apps.course.models import Language, LEVELS
from multiselectfield import MultiSelectField
from apps.accounts.models import CustomUser




#=================================================================================================================        
class Teacher(models.Model):    
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True, verbose_name='User') 
    level = MultiSelectField(max_length=30, verbose_name='Teaching Level', choices=LEVELS, null=True)
    language = models.ManyToManyField(Language,  verbose_name='Languages')
    more_information = models.TextField(verbose_name='Additional Information', null=True, blank=True)
    education = models.TextField(verbose_name='Education', null=True, blank=True)
    work_experience = models.TextField(verbose_name='Work Experience', null=True, blank=True)
    Skills = models.TextField( verbose_name='Skills', null=True, blank=True)
    # video_upload = FileUpload('videos', 'teachers')
    # main_video = models.FileField(upload_to=video_upload.upload_to, verbose_name='Add Video', null=True, blank=True)
    main_video = models.CharField(max_length=500, verbose_name='Video URL', null=True, blank=True)
    update_date = models.DateTimeField(verbose_name='Last Updated', auto_now=True, null=True, blank=True)       
    # branch = models.ManyToManyField(Branch,  verbose_name='Branch')
    is_active = models.BooleanField(verbose_name='Active Status',default=False)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, unique=True, help_text='Use lowercase English letters, numbers and hyphens')
    

    @property
    def more_information_text(self):
        return truncatechars(self.more_information, 100)
    more_information_text.fget.short_description =  ' Additional Information '
    
    @property
    def education_text(self):
        return truncatechars(self.education, 100)
    education_text.fget.short_description =  ' Education '
    
    @property
    def work_experience_text(self):
        return truncatechars(self.work_experience, 100)
    work_experience_text.fget.short_description =  ' Work Experience '
    
    @property
    def Skills_text(self):
        return truncatechars(self.Skills, 100)
    Skills_text.fget.short_description =  ' Skills '
    
    

    def get_value(key):
        for item in Teacher.LEVELS:
            if item[0] == key:
                return item[1] 


    def __str__(self):              
        return f'{self.user}'
    
    def get_absolute_url(self):
        return reverse("teachers_app:teacher_detail", kwargs={"slug": self.slug})
    
    class Meta:
        verbose_name = 'Instructor'
        verbose_name_plural = 'Instructors'

#=======================================================================================================================================

class TeacherStudentCumment(models.Model):
    teacher = models.ForeignKey(Teacher, verbose_name='Instructor', on_delete=models.CASCADE, related_name='comments_teacher')
    commenting_user = models.ForeignKey(CustomUser, verbose_name='Reviewer', on_delete=models.CASCADE, related_name='comments_user1')
    approving_user = models.ForeignKey(CustomUser,on_delete=models.SET_NULL ,null=True, blank=True ,verbose_name='Approving Operator', editable=False, related_name='comments_user2')    
    message_text = models.TextField( verbose_name='User Review')
    is_active = models.BooleanField(default=False, verbose_name='Active Status')
    register_date = jmodels.jDateTimeField(verbose_name='Submission Date',auto_now_add=True)
    cumment_parent = models.ForeignKey('TeacherStudentCumment', on_delete=models.CASCADE, null=True, blank=True, verbose_name='Parent Comment', related_name='cumments_child')
    
    def __str__(self):
        return f'{self.commenting_user}'
    
    class Meta:
        verbose_name = 'Reviewer'
        verbose_name_plural = 'Reviewers'

# class LikeStudentView(models.Model):                   # Not implemented yet
#     student_view = models.ForeignKey(TeacherStudentCumment, on_delete=models.SET_NULL, null=True, verbose_name='Student Review')
#     like_date = jmodels.jDateField(verbose_name='Like Date',auto_now_add=True)
#     user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True)
# 
#     def __str__(self):
#         return f'{self.student_view}'
#     
#     class Meta:
#         verbose_name = 'Like'
#         verbose_name_plural = 'Likes'
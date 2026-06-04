from django.db import models
from django_jalali.db import models as jmodels
# import jdatetime
from django.urls import reverse

# from apps.main.models import Branch
# from utils import FileUpload
from django.template.defaultfilters import truncatechars
from apps.course.models import Language, LEVELS
from multiselectfield import MultiSelectField
from apps.accounts.models import CustomUser
# from ckeditor.fields import RichTextField
# from ckeditor_uploader.fields import RichTextUploadingField




    
#=================================================================================================================        
class Teacher(models.Model):    
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True, verbose_name='کاربر') 
    level = MultiSelectField(max_length=30, verbose_name='سطح تدریس', choices=LEVELS, null=True)
    language = models.ManyToManyField(Language,  verbose_name='نوع زبان')
    more_information = models.TextField(verbose_name='معرفی بیشتر', null=True, blank=True)
    education = models.TextField(verbose_name='تحصیلات', null=True, blank=True)
    work_experience = models.TextField(verbose_name='سوابق شغلی', null=True, blank=True)
    Skills = models.TextField( verbose_name='مهارت ها', null=True, blank=True)
    # video_upload = FileUpload('videos', 'teachers')
    # main_video = models.FileField(upload_to=video_upload.upload_to, verbose_name='افزودن ویدیو', null=True, blank=True)
    main_video = models.CharField(max_length=500, verbose_name='افزودن ویدیو', null=True, blank=True)
    update_date = models.DateTimeField(verbose_name='تاریخ آخرین ویرایش استاد', auto_now=True, null=True, blank=True)       
    # branch = models.ManyToManyField(Branch,  verbose_name='شعبه')
    is_active = models.BooleanField(verbose_name='وضعیت استاد',default=False) #برای نمایش درسایت
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, unique=True, help_text='ازحروف انگلیسی کوچک بدون فاصله ،اعدادو -(دش) استفاده کنید')
    

    # برای کوتاه کردن پاراگراف در پنل مدیریت
    @property
    def more_information_text(self):
        return truncatechars(self.more_information, 100)
    more_information_text.fget.short_description =  '  اطلاعات بیش تر  '
    
    @property
    def education_text(self):
        return truncatechars(self.education, 100)
    education_text.fget.short_description =  '  تحصیلات  '
    
    @property
    def work_experience_text(self):
        return truncatechars(self.work_experience, 100)
    work_experience_text.fget.short_description =  '  سوابق کاری  '
    
    @property
    def Skills_text(self):
        return truncatechars(self.Skills, 100)
    Skills_text.fget.short_description =  ' مهارت ها '
    
    

    
    

    
    def get_value(key):
        for item in Teacher.LEVELS:
            if item[0] == key:
                return item[1] 

        
    def __str__(self):              
        return f'{self.user}'
    
    def get_absolute_url(self):
        return reverse("teachers_app:teacher_detail", kwargs={"slug": self.slug})
    
    class Meta:
        verbose_name = 'استاد'
        verbose_name_plural = 'اساتید'
        


#=======================================================================================================================================

class TeacherStudentCumment(models.Model):
    teacher = models.ForeignKey(Teacher, verbose_name='استاد', on_delete=models.CASCADE, related_name='comments_teacher')
    commenting_user = models.ForeignKey(CustomUser, verbose_name='کاربرنظردهنده', on_delete=models.CASCADE, related_name='comments_user1')
    approving_user = models.ForeignKey(CustomUser,on_delete=models.SET_NULL ,null=True, blank=True ,verbose_name='اپراتور تایید کننده', editable=False, related_name='comments_user2')    
    message_text = models.TextField( verbose_name='دیدگاه کاربر')
    is_active = models.BooleanField(default=False, verbose_name='وضعیت مشاهده توسط مدیر')
    register_date = jmodels.jDateTimeField(verbose_name='تاریخ ارسال پیام',auto_now_add=True)
    cumment_parent = models.ForeignKey('TeacherStudentCumment', on_delete=models.CASCADE, null=True, blank=True, verbose_name='والدنظر', related_name='cumments_child')
    
    def __str__(self):
        return f'{self.commenting_user}'
    
    class Meta:
        verbose_name = 'نظردهنده'
        verbose_name_plural = 'نظردهندگان'

# class LikeStudentView(models.Model):                   وقت نکردم این کلاس رو انجام بدم
#     student_view = models.ForeignKey(TeacherStudentCumment, on_delete=models.SET_NULL, null=True, verbose_name='نظر دانش آموز')
#     like_date = jmodels.jDateField(verbose_name='تاریخ لایک',auto_now_add=True)
#     user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True)

#     def __str__(self):
#         return f'{self.student_view}'
    
#     class Meta:
#         verbose_name = 'لایک'
#         verbose_name_plural = 'لایک ها'
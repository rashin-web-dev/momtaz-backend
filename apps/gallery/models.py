from django.db import models
# from apps.education.models import Branch
# from apps.main.models import Branch
from django_jalali.db import models as jmodels
from apps.accounts.models import CustomUser
import jdatetime
# from utils import FileUpload, RemoteFTPStorage
# from storages.backends.ftp import FTPStorage
# from ftp import FTPStorage


# fs = FTPStorage()


class MediaType(models.Model):
    title = models.CharField(max_length=80, verbose_name='نام نوع رسانه', null=True, blank=True)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    
    def __str__(self) -> str:
        return f'{self.title}'
    
    class Meta:
        verbose_name = 'نوع رسانه'
        verbose_name_plural = 'انواع رسانه'
    

        
class Video(models.Model):
    title = models.CharField(max_length=50, verbose_name='عنوان ویدیو', null=True, blank=True)
    media_type = models.ForeignKey(MediaType, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='ویدیو مربوط به بخش')
    branch = models.ForeignKey('main.Branch', on_delete=models.SET_NULL, null=True, blank=True, verbose_name='شعبه')
    description = models.TextField(verbose_name='توضیحات', null=True, blank=True)
    main_video = models.CharField(max_length=500, verbose_name='افزودن ویدیو', null=True, blank=True)
    register_date = jmodels.jDateField(verbose_name='تاریخ اضافه کردن ویدیو',auto_now_add=True)
    publish_date = jmodels.jDateField(verbose_name='تاریخ انتشارویدیو', default=jdatetime.date.today(), null=True, blank=True, help_text='فرمت: 07-04-1402' )
    slug = models.SlugField(max_length=50, verbose_name='slug', null=True, blank=True, default='')
    approving_user = models.ForeignKey(CustomUser,on_delete=models.SET_NULL ,null=True, blank=True ,verbose_name='اپراتور فعال کننده ', related_name='operator_active', editable=False)
    is_active = models.BooleanField(default=False, verbose_name='وضعیت فعال/غیرفعال')
    
    def __str__(self):                        
        return f'{self.media_type} - {self.branch}'

    class Meta:
        ordering = ['-id']
        verbose_name = 'ویدیو'
        verbose_name_plural = 'ویدیوها'

#==============================================================================================================   
class Pictures(models.Model):
    media_type = models.ForeignKey(MediaType, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='تصویر مربوط به ')
    main_img =models.CharField(max_length=500,  verbose_name='تصویر', null=True, blank=True)
    # main_img =models.FileField(  verbose_name='تصویر', upload_to='files/', storage=FTPStorage, null=True, blank=True)

    register_date = jmodels.jDateField(verbose_name='تاریخ اضافه کردن تصویر',auto_now_add=True)
    is_active = models.BooleanField(default=False, verbose_name='وضعیت فعال/غیرفعال')
    
    def __str__(self):                        
        return f'{self.media_type} '
    
    class Meta:
        verbose_name = 'تصویر'
        verbose_name_plural = 'تصاویر'
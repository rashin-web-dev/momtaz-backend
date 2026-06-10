from django.db import models
from django_jalali.db import models as jmodels
from apps.accounts.models import CustomUser
import jdatetime


class MediaType(models.Model):
    title = models.CharField(max_length=80, verbose_name='Media Type', null=True, blank=True)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    
    def __str__(self) -> str:
        return f'{self.title}'
    
    class Meta:
        verbose_name = 'Media Type'
        verbose_name_plural = 'Media Types'
    
        
class Video(models.Model):
    title = models.CharField(max_length=50, verbose_name='Video Title', null=True, blank=True)
    media_type = models.ForeignKey(MediaType, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Media Section')
    branch = models.ForeignKey('main.Branch', on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Branch')
    description = models.TextField(verbose_name='Description', null=True, blank=True)
    main_video = models.CharField(max_length=500, verbose_name='Video URL', null=True, blank=True)
    register_date = jmodels.jDateField(verbose_name='Registration Date',auto_now_add=True)
    publish_date = jmodels.jDateField(verbose_name='Publish Date', default=jdatetime.date.today(), null=True, blank=True, help_text='Format: YYYY-MM-DD' )
    slug = models.SlugField(max_length=50, verbose_name='slug', null=True, blank=True, default='')
    approving_user = models.ForeignKey(CustomUser,on_delete=models.SET_NULL ,null=True, blank=True ,verbose_name='Approving Operator', related_name='operator_active', editable=False)
    is_active = models.BooleanField(default=False, verbose_name='Active Status')
    
    def __str__(self):                        
        return f'{self.media_type} - {self.branch}'

    class Meta:
        ordering = ['-id']
        verbose_name = 'Video'
        verbose_name_plural = 'Videos'

#==============================================================================================================   
class Pictures(models.Model):
    media_type = models.ForeignKey(MediaType, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Picture Section')
    main_img =models.CharField(max_length=500,  verbose_name='Picture', null=True, blank=True)
    # main_img =models.FileField(  verbose_name='Picture', upload_to='files/', storage=FTPStorage, null=True, blank=True)

    register_date = jmodels.jDateField(verbose_name='Registration Date',auto_now_add=True)
    is_active = models.BooleanField(default=False, verbose_name='Active Status')
    
    def __str__(self):                        
        return f'{self.media_type} '
    
    class Meta:
        verbose_name = 'Picture'
        verbose_name_plural = 'Pictures'
from django.db import models
from django_jalali.db import models as jmodels
import jdatetime

class PhoneNumber(models.Model):
    phone_number = models.CharField(max_length=11, verbose_name='شماره تماس')
    line_owner = models.CharField(max_length=70, verbose_name='مالک خط')
    is_active = models.BooleanField(verbose_name='فعال/غیرفعال بودن خط',default=False)
    
    def __str__(self) :
        return f'{self.phone_number}'
    
    class Meta:
        verbose_name = 'شماره تماس'
        verbose_name_plural = 'لیست شماره های تماس آموزشگاه'


class Branch(models.Model):
    branch_name = models.CharField(max_length=15,  verbose_name='نام شعبه')
    branch_address = models.CharField(max_length=150,  verbose_name='آدرس شعبه')
    branch_phone = models.ManyToManyField(PhoneNumber, blank=True, verbose_name='شماره تماس شعبه', related_name='branchs_of_number')#بپرس هرشعبه یه شماره داره یا چنتا
    branch_manager = models.CharField(max_length=15,  verbose_name='مدیر شعبه')
    branch_img = models.CharField(max_length=500, verbose_name='تصویر شعبه', null=True, blank=True) # new
    manager_mobile = models.CharField(max_length=15,  verbose_name='شماره تماس مدیر')
    register_date = jmodels.jDateField(verbose_name='تاریخ اضافه کردن شعبه',auto_now_add=True)
    publish_date = jmodels.jDateField(verbose_name='تاریخ انتشاراطلاعات شعبه', default=jdatetime.date.today(), null=True, blank=True )
    update_date = jmodels.jDateField(verbose_name='تاریخ آخرین ویرایش شعبه', auto_now=True, null=True, blank=True)
    is_active = models.BooleanField(verbose_name='وضعیت شعبه',default=False)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    def __str__(self) :
        return f'{self.branch_name}'
    
    class Meta:
        verbose_name = 'شعبه'
        verbose_name_plural = 'شعبه ها'
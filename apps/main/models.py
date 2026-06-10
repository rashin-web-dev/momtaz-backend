from django.db import models
from django_jalali.db import models as jmodels
import jdatetime

class PhoneNumber(models.Model):
    phone_number = models.CharField(max_length=15, verbose_name='Phone Number')
    line_owner = models.CharField(max_length=70, verbose_name='Line Owner')
    is_active = models.BooleanField(verbose_name='Active Status',default=False)
    
    def __str__(self) :
        return f'{self.phone_number}'
    
    class Meta:
        verbose_name = 'Phone Number'
        verbose_name_plural = 'Contact Numbers'


class Branch(models.Model):
    branch_name = models.CharField(max_length=50,  verbose_name='Branch Name')
    branch_address = models.CharField(max_length=150,  verbose_name='Address')
    branch_phone = models.ManyToManyField(PhoneNumber, blank=True, verbose_name='Phone Numbers', related_name='branchs_of_number')
    branch_manager = models.CharField(max_length=50,  verbose_name='Branch Manager')
    branch_img = models.CharField(max_length=500, verbose_name='Branch Image', null=True, blank=True)
    manager_mobile = models.CharField(max_length=15,  verbose_name='Manager Mobile')
    register_date = jmodels.jDateField(verbose_name='Registration Date',auto_now_add=True)
    publish_date = jmodels.jDateField(verbose_name='Publish Date', default=jdatetime.date.today(), null=True, blank=True )
    update_date = jmodels.jDateField(verbose_name='Last Updated', auto_now=True, null=True, blank=True)
    is_active = models.BooleanField(verbose_name='Active Status',default=False)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    def __str__(self) :
        return f'{self.branch_name}'
    
    class Meta:
        verbose_name = 'Branch'
        verbose_name_plural = 'Branches'
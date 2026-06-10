from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin, User
from django.utils import timezone
from utils import FileUpload
from django.utils.functional import cached_property
from django.utils.html import format_html
from django_jalali.db import models as jmodels
from PIL import Image as Im
from apps.main.models import Branch


    
class CustomUserManager(BaseUserManager):
    def create_user(self, mobile_number, name='', family='',branch=None, active_code=None, gender=None, rank=None, national_id=None,birth_date= None, email=None, password=None):
        if not mobile_number:
            raise ValueError('Mobile number is required')
        user = self.model(
            mobile_number=mobile_number,
            email=self.normalize_email(email),
            name=name,
            family=family,
            branch=branch,
            active_code=active_code,
            national_id=national_id,
            birth_date=birth_date,
            gender=gender,
            rank=rank
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, mobile_number, name, family, branch=None, password=None, active_code=None, gender=None, birth_date=None, national_id=None, email=None):
        user = self.create_user(
            mobile_number=mobile_number,
            email=email,
            name=name,
            family=family,
            branch=branch,
            active_code=active_code,
            gender=gender,
            national_id=national_id,
            birth_date=birth_date,
            password=password
        )
        user.is_active = True
        user.national_id = national_id
        user.rank = 'Admin'
        user.is_superuser = True
        user.save(using=self._db)
        return user

    
class CustomUser(AbstractBaseUser, PermissionsMixin):
    mobile_number = models.CharField(
                    max_length=15, unique=True, verbose_name='Mobile Number')
    email = models.EmailField(max_length=200, blank=True, null=True, verbose_name='Email')
    name = models.CharField(max_length=50, blank=True, verbose_name='First Name')
    family = models.CharField(max_length=50, blank=True, verbose_name='Last Name')
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, verbose_name='Branch', null=True, blank=True,)
    national_id = models.CharField(max_length=20, verbose_name='National ID', unique=True,  blank=True, null=True)
    birth_date = jmodels.jDateField(verbose_name='Birth Date', null=True, blank=True, help_text='Format: YYYY-MM-DD')
    address = models.TextField(verbose_name='Address', null=True, blank=True)      
    img_upload = FileUpload('images', 'user')
    # main_img = models.ImageField(upload_to=img_upload.upload_to, verbose_name='Profile Image', null=True, blank=True)
    main_img = models.CharField(max_length=500, verbose_name='Profile Image', null=True, blank=True)

    GENDER_CHOICES = (('True', 'Male'), ('False', 'Female'))
    gender = models.CharField(
                max_length=50, blank=True, choices=GENDER_CHOICES, default='True', null=True, verbose_name='Gender')
    register_date = jmodels.jDateField(default=timezone.now, verbose_name='Registration Date')
    is_active = models.BooleanField(default=False, verbose_name='Status')
    
    RANK_CHOICES = (('Admin', 'Administrator'), ('Teacher', 'Instructor'), ('Student', 'Student'))
    rank = models.CharField(
                    max_length=50, blank=True, choices=RANK_CHOICES, null=True, verbose_name='Role')
    
    active_code = models.CharField(max_length=100, blank=True, null=True, verbose_name='Activation Code')

    USERNAME_FIELD = 'mobile_number'
    REQUIRED_FIELDS = ['name', 'family']

    objects = CustomUserManager()
    
    

# ===============================================================    
    # def save(self, commit=True, *args, **kwargs):
    #     if commit:
    #         image_resize(self.main_img)
    #         super().save(*args, **kwargs)
            

# ===============================================================    

    @cached_property
    def display_image(self):
        html = '<img src="{img}">'  
        if self.main_img  :
            return format_html(html, img=self.main_img)
        return format_html(html, img='/static/media/images/icons/nophoto.png')
    
    display_image.short_description = 'Profile Photo'


    
    def __str__(self):
        return self.name+' '+self.family

    @property
    def is_staff(self):
        if self.rank == 'Admin'  or  self.rank == 'Teacher' and self.is_active==True:
            return True
    
    class Meta: 
        verbose_name = 'User'
        verbose_name_plural = 'Users'

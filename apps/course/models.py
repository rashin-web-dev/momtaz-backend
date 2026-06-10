from django.db import models
from django_jalali.db import models as jmodels
from django.urls import reverse
from django.template.defaultfilters import truncatechars

class Language(models.Model):
    language_name = models.CharField(max_length=30, verbose_name='Language Name')
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)

    def __str__(self):                
        return self.language_name
    
    class Meta:
        verbose_name = 'Language'
        verbose_name_plural = 'Available Languages'
  
#=================================================================================================================        
class Book(models.Model): 
    book_name = models.CharField(max_length=30, verbose_name='Book Title', unique=True)
    language = models.ForeignKey(Language,  verbose_name='Language', on_delete=models.SET_NULL, blank=True, null=True)
    term_number = models.CharField(max_length=30, verbose_name='Term Number', null=True, blank=True)
    # img_upload = FileUpload('images', 'books')
    # book_img = models.ImageField(upload_to=img_upload.upload_to, verbose_name='Book Image', null=True, blank=True)
    book_img = models.CharField(max_length=500, verbose_name='Book Image', null=True, blank=True)
    book_detail = models.TextField(max_length=120, verbose_name='Book Details', null=True, blank=True)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    
    def __str__(self):                
        return f'{self.book_name} - {self.language}'
            
    class Meta:
        verbose_name = 'Textbook'
        verbose_name_plural = 'Textbooks'
        
#=================================================================================================================        
LEVELS = [  
        ('child', 'Child'),
        ('teenager', 'Teen'),
        ('adult', 'Adult'),
    ] 
class Course(models.Model): 
    course_name = models.CharField(max_length=30, verbose_name='Course Name')
    # img_upload = FileUpload('images', 'courses')
    # course_img = models.ImageField(upload_to=img_upload.upload_to, verbose_name='Course Image', null=True, blank=True)
    level = models.CharField(max_length=30, verbose_name='Course Level', choices=LEVELS, blank=True, null=True)
    language = models.ForeignKey(Language,  verbose_name='Language', on_delete=models.CASCADE)
    more_information = models.TextField(verbose_name='Course Description', null=True, blank=True)
    update_date = models.DateTimeField(verbose_name='Last Updated', auto_now=True, null=True, blank=True)    
    register_date = jmodels.jDateField(verbose_name='Registration Date',auto_now_add=True, null=True, blank=True)
    book = models.ManyToManyField(Book, blank=True, verbose_name='Textbooks')  
    slug = models.SlugField(unique=True, max_length=30, verbose_name='slug', help_text='Use lowercase English letters, numbers and hyphens (dash) without spaces') 
    is_active = models.BooleanField(default=False, verbose_name='Active/Inactive')
    # students = models.IntegerField( verbose_name='Number of Students',blank=True, null=True, editable=False)
    students = models.BigIntegerField( verbose_name='Number of Students',blank=True, null=True)
    

    class Meta:
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'

    def get_value(key):
        for item in LEVELS:
            if item[0] == key:
                return item[1]

    
    @property
    def more_information_text(self):
        return truncatechars(self.more_information, 100)
    
    more_information_text.fget.short_description =  ' Additional Information '
    
    # To get branches where this course has active terms
    def get_branch(self):
        branchs = []
        for term in self.terms_of_course.filter():
            branch = term.branch.branch_name 
            if branch not in branchs:
                branchs.append(branch)
        return branchs
    
    def get_absolute_url(self):
        return reverse("courses_app:course_detail", kwargs={"slug": self.slug})

    
    def save(self, *args, **kwargs):
        # self.students = self.get_students()

        super(Course, self).save(*args, **kwargs)
        
    
    def __str__(self):
        return f'{self.course_name}'


from django.db import models
from django_jalali.db import models as jmodels
# from ckeditor_uploader.fields import RichTextUploadingField
# from utils import FileUpload
from django.urls import reverse
from django.template.defaultfilters import truncatechars

class Language(models.Model):
    language_name = models.CharField(max_length=30, verbose_name='نام زبان')
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)

    def __str__(self):                        
        return self.language_name
    
    class Meta:
        verbose_name = 'زبان'
        verbose_name_plural = 'لیست زبان های موجود'
 
#=================================================================================================================        
class Book(models.Model): 
    book_name = models.CharField(max_length=30, verbose_name='نام کتاب', unique=True)
    language = models.ForeignKey(Language,  verbose_name='نوع زبان', on_delete=models.SET_NULL, blank=True, null=True)
    term_number = models.CharField(max_length=30, verbose_name='تعدادترم', null=True, blank=True)
    # img_upload = FileUpload('images', 'books')
    # book_img = models.ImageField(upload_to=img_upload.upload_to, verbose_name='تصویرکتاب', null=True, blank=True)
    book_img = models.CharField(max_length=500, verbose_name='تصویرکتاب', null=True, blank=True)
    book_detail = models.TextField(max_length=120, verbose_name='جزئیات کتاب', null=True, blank=True)
    slug = models.SlugField(max_length=30, verbose_name='slug', null=True, blank=True)
    
    def __str__(self):                        
        return f'{self.book_name} - {self.language}'
            
    class Meta:
        verbose_name = 'کتاب'
        verbose_name_plural = 'کتاب ها'
        
#=================================================================================================================        
LEVELS = [  
        ('child', 'خردسال'),
        ('teenager', 'نوجوان'),
        ('adult', 'بزرگسال'),
    ] 
class Course(models.Model): 
    course_name = models.CharField(max_length=30, verbose_name='نام دوره')
    # img_upload = FileUpload('images', 'courses')
    # course_img = models.ImageField(upload_to=img_upload.upload_to, verbose_name='تصویردوره', null=True, blank=True)
    level = models.CharField(max_length=30, verbose_name='سطح دوره', choices=LEVELS, blank=True, null=True)
    language = models.ForeignKey(Language,  verbose_name='نوع زبان', on_delete=models.CASCADE)
    more_information = models.TextField(verbose_name='معرفی دوره', null=True, blank=True)
    update_date = models.DateTimeField(verbose_name='تاریخ آخرین ویرایش دوره', auto_now=True, null=True, blank=True)   
    register_date = jmodels.jDateField(verbose_name='تاریخ اضافه کردن دوره',auto_now_add=True, null=True, blank=True)
    book = models.ManyToManyField(Book, blank=True, verbose_name='کتاب ها')  
    slug = models.SlugField(unique=True, max_length=30, verbose_name='slug', help_text='ازحروف انگلیسی کوچک بدون فاصله ،اعداد و - (دش) استفاده کنید') 
    is_active = models.BooleanField(default=False, verbose_name='فعال/غیرفعال بودن دوره')
    # students = models.IntegerField( verbose_name='تعداد دانش آموزان',blank=True, null=True, editable=False)
    students = models.BigIntegerField( verbose_name='تعداد دانش آموزان',blank=True, null=True)
    

    class Meta:
        verbose_name = 'دوره آموزشی'
        verbose_name_plural = 'دوره های آموزشی'

    def get_value(key):
        for item in LEVELS:
            if item[0] == key:
                return item[1]

    
    # برای کوتاه کردن پاراگراف در ادمین
    @property
    def more_information_text(self):
        return truncatechars(self.more_information, 100)
    
    more_information_text.fget.short_description =  '  اطلاعات بیش تر  '
    
    # برای نمایش شعبه هایی که ترم های آن دوره وجود دارند.
    def get_branch(self):
        branchs = []
        for term in self.terms_of_course.filter():
            branch = term.branch.branch_name 
            if branch not in branchs:
                branchs.append(branch)
        return branchs
    
    def get_absolute_url(self):
        return reverse("courses_app:course_detail", kwargs={"slug": self.slug})

    # def get_students(self):
    #     # Check if the Course instance has been saved
    #     if self.pk is None:
    #         return 0
        
    #     # Get all terms related to the course
    #     terms = self.terms_of_course.all()
        
    #     # Initialize a counter for the total number of students
    #     total_students = 0
        
    #     # Iterate through each term and sum up the number of students
    #     for term in terms:
    #         print(term)
    #         total_students += term.calc_term.count()
        
    #     return total_students
        
    def save(self, *args, **kwargs):
        # self.students = self.get_students()

        super(Course, self).save(*args, **kwargs)
    
    
    def __str__(self):
        return f'{self.course_name}'


from django.contrib import admin
from .models import Language, Book, Course
from apps.teacher.models import Teacher
from admin_decorators import short_description


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('language_name', 'slug')
    list_filter = ('language_name',)
    search_fields = ('language_name',)
    ordering = ('language_name',)
    
    
    
    class Media:
            css = {
                'all': ('css/admin_style.css',)
            }
#===================================================================================================   
@admin.register(Book)
class BooksAdmin(admin.ModelAdmin):
    list_display = ('book_name', 'language', 'term_number', 'book_img', 'book_detail', 'slug')
    list_filter = ('language',)
    search_fields = ('book_name',)
    ordering = ('language',)
    class Media:
            css = {
                'all': ('css/admin_style.css',)
            }
#===================================================================================================   
class TeacherInlineAdmin(admin.TabularInline):
    model = Teacher


def de_active_course(modeladmin, request, queryset):
    res = queryset.update(is_active = False)
    message = f'تعداد {res} دوره غیرفعال شد'
    modeladmin.message_user(request, message)

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'students', 'display_level', 'language', 'display_branchs', 'more_information_text','display_books', 'display_terms_book', 'is_active', 'register_date', 'slug')
    list_filter = ('is_active', 'course_name','language','level', )
    search_fields = ('language', 'course_name','language','level', )
    ordering = ('language',)
    filter_horizontal = ('book',)
    actions = [de_active_course, ]
    list_editable = ['is_active',]
    
    @short_description('تعدادترم')
    def display_terms_book(self, obj): 
        term_numbers_list = [int(book.term_number) for book in obj.book.all()]
        
        return sum(term_numbers_list)
    
    @short_description('کتاب ها')
    def display_books(self, obj):
        books_list = [book.book_name for book in obj.book.all()]
        return books_list
    
    @short_description('شعبه ها')
    def display_branchs(self, obj):
        return (obj.get_branch())
    
    @short_description('سطح دوره')
    def display_level(self, obj):
        return (Course.get_value(obj.level))
        
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
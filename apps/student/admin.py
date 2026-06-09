from django.contrib import admin
from .models import Student
from apps.education.models import Term
from apps.score.models import Scores
from apps.accounts.models import CustomUser
from admin_decorators import short_description
import jdatetime
from django.shortcuts import  redirect
from actions import export_as_xls
from django.utils.html import format_html



class ScoresInlineAdmin(admin.TabularInline):
    model = Scores

    
@admin.register(Student)    
class StudentAdmin( admin.ModelAdmin):
    def get_queryset(self, request):    # برای زمانی که استاد وارد پنل مدیریت برای اعمال نمرات می شود فقط دانش آموزان مربوط به استاد لاگین شده قابل مشاهده وویرایش باشند
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        students = Student.objects.filter(term_id__teacher_id__user_id = request.user).values_list('id', flat=True)
        return qs.filter(id__in=students)
    # =====================================================
    @admin.action(description='ارسال پیام') # جهت ارسال پیام گروهی
    def send_message(self, request, queryset):      
        mobile_numbers = []
        for obj in queryset:
            mobile_number = obj.user.mobile_number
            mobile_numbers.append(mobile_number)

        return redirect('student_app:send_messages', {'mobile_numbers':mobile_numbers}) 
    # =====================================================
        
    def get_actions(self, request):   # برای غیرفعال کردن اکشن ارسال پیام برای کاربران اساتید
            actions = super(StudentAdmin, self).get_actions(request)
            if not request.user.is_superuser:
                if 'send_message' in actions:
                    del actions['send_message']
            return actions
    # =====================================================
    # برای نمایش کاربران با رنک دانش آموز و ترم های درحال برگزاری یا درحال ثبت نام هنگام افزودن دانش آموز
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'user':
            kwargs["queryset"] = CustomUser.objects.filter(rank = 'Student')
        elif db_field.name == 'term':
            kwargs["queryset"] = Term.objects.filter(term_condition__in = ['registering', 'performing'])
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    # =====================================================
    @short_description('شماره تماس')
    def user_mobile(self, obj):
        return obj.user.mobile_number
    
    # =====================================================
    @admin.display(description='نام ونام خانوادگی')
    def user_info(self, obj):
        return f'{obj.user.name} {obj.user.family}'
  
    # =====================================================
    @short_description('آدرس')
    def user_address(self, obj):
        return obj.user.address or '-'
    
    # =====================================================
    @short_description('تصویر دانش آموز')
    def display_image(self, obj):
        if obj.user.main_img:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:50%;" />',
                obj.user.main_img
            )
        return '-'
    # =====================================================
    @short_description('شعبه')
    def display_branch(self, obj):
        return obj.user.branch
        
    # =====================================================
    # جهت محاسبه تقریبی سن
    @short_description('سن')
    def user_age(self, obj):
        if obj.user.birth_date :
            return f'{round((jdatetime.date.today() - obj.user.birth_date ).total_seconds()/(24*60*60*30*12))} سال' 
        return 'ثبت نشده'
    
    # =====================================================

            
    list_display = ( 'display_image', 'user', 'user_mobile','user_age', 'display_branch', 'placement', 
                    'term', 'score_active', 'cost',
                    'price_paid', 'remaining_cost','user_address')
    list_filter = ('user__branch', 'placement', 'term__course', 'term__teacher', 'term')
    search_fields = ('user__family', 'user__name')
    # ordering = (  '')
    list_editable = ('placement', 'score_active' )
    # inlines = (ScoresInlineAdmin,)
    # export_as_xls   ماژولی برای گرفتن اکسل اطلاعات از کوئری
    actions = [ send_message,export_as_xls]
    
    def save_related(self, request, form, formsets, change,):
        super().save_related(request, form, formsets, change)        
        form.instance.save()

        
    


    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
        js = (
            'https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js', # jquery
            'js/admin_script.js',       
        )


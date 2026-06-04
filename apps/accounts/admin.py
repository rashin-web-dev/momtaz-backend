from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .forms import UserChangeForm, UserCreationForm
from .models import CustomUser
from apps.student.models import Student
from apps.teacher.models import Teacher
from apps.education.models import  Term 



class StudentInlineAdmin(admin.TabularInline):
    model = Student
    extra = 1

    def save_formset(self, request, form, formset, change):
        
        formset.save()       
        if not change:
            for f in formset.forms:
                obj = f.instance 
                obj.user = request.user
                obj.save()

    # # برای ذخیره اپراتوری که دانش آموز راتعیین سطح کرده 
    # def save_model(self, request, obj, form, change):
    #     field = 'placement'
    #     super().save_model(request, obj, form, change)        
    #     if change and field in form.changed_data and form.cleaned_data.get(field):
    #         obj.approving_user = request.user
    #     elif form.cleaned_data.get(field):
    #         obj.approving_user = request.user
    #     obj.save()
    # fk_name = "user"
    


    # برای نمایش کاربران دانش آموز در هنگام انتخاب کاربر در بخش دانش آموزو ترم های درحال برگزاری یادرحال ثبت نام
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'user':
            kwargs["queryset"] = CustomUser.objects.filter(rank = 'Student')
        elif db_field.name == 'term':
            kwargs["queryset"] = Term.objects.filter(term_condition__in = ['registering', 'performing'])
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    

    
class TeacherInlineAdmin(admin.TabularInline):
    model = Teacher

class CustomUserAdmin(UserAdmin):
    form = UserChangeForm
    add_form = UserCreationForm

    list_display = ( 'display_image', 'name', 'family', 'branch', 'mobile_number', 'rank', 'register_date',  'gender', 'national_id', 'birth_date', 'is_active', 'rank', 'address')
    list_filter = ('is_active', 'rank', 'branch', 'register_date')

    fieldsets = (
        (None, {"fields": ('mobile_number','password')}),
        ('Personal info', {"fields": ( 'main_img', 'name', 'family', 'branch', 'rank', 'gender', 'national_id', 'birth_date', 'is_active', 'address')}),
        # ('Permissions', {"fields": ( 'groups', 'user_permissions', 'is_superuser')})
    )
    add_fieldsets = (
        (None, {"fields": ('main_img','mobile_number',  'name', 'family', 'branch', 'gender', 'rank', 'national_id', 'birth_date', 'address', 'password1', 'password2')}),        
    )
    search_fields = ('mobile_number','name', 'family', 'address', 'register_date')
    ordering = ('family','birth_date', 'register_date')
    filter_horizontal = ('groups', 'user_permissions')
    readonly_fields = ['display_image']
    list_editable = ('is_active',)
    # inlines = []
                
    def change_view(self, request, object_id, form_url='', extra_context=None):
        self.inlines = []
        object = self.model.objects.filter(pk=object_id)
        for obj in object:       
            if obj and obj.rank == 'Student':
                self.inlines = [StudentInlineAdmin]
                
            elif obj and obj.rank == 'Teacher':
                self.inlines = [TeacherInlineAdmin]
                self.fieldsets =[(None, {"fields": ('mobile_number','password')}),('Personal info', {"fields": ( 'main_img', 'name', 'family', 'branch', 'rank', 'gender', 'national_id', 'birth_date','is_active','address')}),
                    ('Permissions', {"fields": ( 'groups', 'user_permissions', 'is_active')}),]
            elif obj and obj.rank == 'Admin':
                self.fieldsets =[(None, {"fields": ('mobile_number','password')}),('Personal info', {"fields": ( 'main_img', 'name', 'family', 'branch', 'rank', 'gender', 'national_id', 'birth_date','is_active','address')}),
                ('Permissions', {"fields": ( 'groups', 'user_permissions', 'is_superuser')}),]
            return super().change_view(request,object_id,form_url=form_url,extra_context=extra_context)
        

                    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
        js = (
            'https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js', # jquery
            'js/admin_script.js',       
        )

admin.site.register(CustomUser, CustomUserAdmin)
# =====================================================================================================


from django.contrib import admin
from .models import Teacher, TeacherStudentCumment
from admin_decorators import short_description
from apps.accounts.models import CustomUser
from django.utils.html import format_html




#===================================================================================================    

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ( 'display_image', 'user', 'display_mobile', 'display_branch', 'level', 'display_language_teachers', 'is_active' , 
    'update_date')
    list_filter = ('user__branch', 'language', 'is_active')
    search_fields = (  'user__family', 'user__name')
    ordering = ('user', 'language')
    list_editable = ['is_active',]
    # filter_horizontal = ('branch',)
    # =====================================================
    @short_description('Instructor Photo')
    def display_image(self, obj):
        if obj.user.main_img:
            return format_html(
                '<img src="{}" width="50" height="50" style="border-radius:50%;" />',
                obj.user.main_img
            )
        return '-'
    # =====================================================
    @short_description('Branch')
    def display_branch(self, obj):
        return obj.user.branch
        
    # =====================================================
    @short_description('Mobile')
    def display_mobile(self, obj):
        return obj.user.mobile_number
        
    # =====================================================
    # To display only users with Teacher rank when adding a teacher
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'user':
            kwargs["queryset"] = CustomUser.objects.filter(rank = 'Teacher')
        return super().formfield_for_foreignkey(db_field, request, **kwargs)
    
    
    # To display many-to-many fields
    # @short_description('Branches') 
    # def display_brnchs_teachers(self, obj):
    #     return ' ,'.join([branch.branch_name for branch in obj.branch.all()])

    @short_description('Languages') 
    def display_language_teachers(self, obj):
        return ' ,'.join([language.language_name for language in obj.language.all()])
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
    
    
    
#===================================================================================================    

@admin.register(TeacherStudentCumment)
class CummentAdmin(admin.ModelAdmin):
    # To track which user activated the comment status
    def save_model(self, request, obj, form, change):
        field = 'is_active'
        super().save_model(request, obj, form, change)
        if change and field in form.changed_data and form.cleaned_data.get(field):
            obj.approving_user = request.user
            obj.save()
            
    list_display = ('teacher','commenting_user', 'message_text',
                'is_active', 'approving_user',
                    'register_date')
    list_filter = ('teacher', 'is_active')
    search_fields = ('message_text',)
    list_editable = ('is_active',)
    ordering = ('is_active',)
    

    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
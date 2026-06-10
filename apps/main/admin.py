from django.contrib import admin
from .models import Branch, PhoneNumber
from admin_decorators import short_description


@admin.register(PhoneNumber)
class PhoneNumberAdmin(admin.ModelAdmin):
    list_display = ('phone_number', 'line_owner', 'is_active')
    list_filter = ['phone_number', ]
    list_editable = ['is_active', ]
    search_fields = ['line_owner', ]
    
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('branch_name', 'is_active', 'register_date', 'branch_address', 'branch_manager', 'manager_mobile', 'display_branch_phones')
    filter_horizontal= ('branch_phone',) 
    ordering = ('branch_name',)
    list_editable = ['is_active',]
    
    @short_description('Branch Phone Numbers')
    def display_branch_phones(self, obj):
        return '-'.join([phone.phone_number for phone in obj.branch_phone.all()])
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
from django.contrib import admin
from .models import Date
from admin_decorators import short_description

@admin.register(Date)
class DateAdmin(admin.ModelAdmin):
    list_display = ('term', 
                    'start_date', 'get_end_date', 'register_date', 'update_date', 'display_days_week')
    list_filter = ('start_date',)
    search_fields = ('start_date',)
    ordering = ('start_date',)
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
    def has_add_permission(self, request, obj=None):
        return False
    

    
    @short_description('تاریخ پایان') 
    def get_end_date(self, obj):
        return obj.term.end_date

    @short_description('روزهای برگزاری')
    def display_days_week(self, obj):
        date_list_str = ", ".join([date for date in obj.week_days]) 
        return date_list_str
            


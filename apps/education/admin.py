from django.contrib import admin
from .models import Term, Cost
from apps.calender.models import Date
from admin_decorators import short_description
from django.db.models.aggregates import Count
from django.db import transaction
# =================================================================
class CostInlineAdmin(admin.TabularInline):
    model = Cost

    
class DateInlineAdmin(admin.TabularInline):
    model = Date
    

    
@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ('course','book_ed', 'meeting_ed', 'display_term_condition', 'count_total_cost', 'teacher', 
                    'branch', 'count_students_of_term','register_date', )
    list_filter = ('term_condition', 'branch', 'course', )
    search_fields = ('meeting_ed',)
    ordering = ('meeting_ed',)
    inlines = [DateInlineAdmin, CostInlineAdmin, ]
    
    def get_queryset(self, *args, **kwargs):
        qs = super(TermAdmin, self).get_queryset(*args, **kwargs)
        qs = qs.annotate(student = Count('calc_term'))
        return qs

    @short_description('Days of Week')
    # def display_days_week(self, obj):
    #     date_list_str = ", ".join([date for date in obj.date_term.week_days]) 
    #     return date_list_str
    @short_description('Number of Students') 
    def count_students_of_term(self, obj):
        return obj.student
    
    @short_description('Total Cost') 
    def count_total_cost(self, obj):
        return obj.cost_of_term.total_term_price

    @short_description('Book Edition') 
    # def book_ed(self, obj):
    #     return obj.course.book_ed

    def duplicate_term(self, request, queryset):
        for term in queryset:
            with transaction.atomic():
                new_term = term
                new_term.pk = None
                new_term.meeting_ed += 1
                new_term.save()

                # Duplicate DateAttribute objects
                # for date_attribute_obj in term.date_term.all():
                #     date_attribute_obj.pk = None
                #     date_attribute_obj.term = new_term
                #     date_attribute_obj.save()

                # Duplicate Cost object
                # cost_obj = term.cost_of_term
                # if cost_obj:
                #     new_cost = Cost.objects.create(
                #         meeting_number=cost_obj.meeting_number,
                #         start_time=cost_obj.start_time,
                #         end_time=cost_obj.end_time,
                #         meeting_price=cost_obj.meeting_price,
                #         total_term_price=cost_obj.total_term_price,
                #         branch=cost_obj.branch,
                #         course=cost_obj.course,
                #         term=new_term
                #     )

                # Calculate the total cost for the new term
                # total_cost = self.count_total_cost(new_term)
                # if total_cost is not None:
                #     new_term.count_total_cost = total_cost
                new_term.save()

    duplicate_term.short_description = "Duplicate Term"
    
    # actions = ['duplicate_term']
    
    
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
    
    @short_description('Term Status')
    def display_term_condition(self, obj):
        return (Term.get_value(obj.term_condition))

@admin.register(Cost)
class CostAdmin(admin.ModelAdmin):
    list_display = ('term', 'meeting_number', 'meeting_price',
                    'branch', 'start_time', 'end_time', 'total_term_price', 'register_date', 'update_date', )
    list_filter = ('term', 'branch')
    search_fields = ('term', 'branch')
    ordering = ('term', 'branch')
    
    # To disable add option for cost since it should be added inline within Term class
    def has_add_permission(self, request, obj=None):
        return False
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }
    
    @short_description('Term Status')
    def display_term_condition(self, obj):
        return (Term.get_value(obj.term_condition))
    

from django.contrib import admin
from .models import Scores
from apps.student.models import Student
from admin_decorators import short_description



@admin.register(Scores)
class ScoresAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        students = Student.objects.filter(term_id__teacher_id__user_id = request.user).values_list('id', flat=True)
        return qs.filter(student_id__in=students)
    
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == 'student':
            if request.user.rank == 'Teacher':       
                kwargs["queryset"] = Student.objects.filter(term_id__teacher_id__user_id = request.user)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)

    
    

        
    list_display = ('student', 'term', 'speaking', 'listening', 'reading', 'video', 'workbook', 'presence', 'speaking_exam', 'writing_exam', 'finall_score', 'acceptance')
    ordering = ('student',)
    search_fields = ('student',)
    list_filter = ('term',)
    
    
    
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }


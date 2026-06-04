from django.contrib import admin
from .models import Video, MediaType, Pictures


@admin.register(MediaType)
class MediaTypeAdmin(admin.ModelAdmin):
    list_display =('title', 'slug')
#===================================================================================================    


@admin.register(Video)
class VideosAdmin(admin.ModelAdmin):
    list_display = ('branch','is_active', 'title', 'media_type', 'description',
                    'slug','approving_user', 'register_date', 'publish_date', 'main_video',
                    )
    list_filter = ('branch', 'is_active', 'media_type')
    search_fields = ('media_type', 'title', 'branch')
    ordering = ('branch',)
    list_editable = ['is_active',]
    
    
    def save_model(self, request, obj, form, change):
        field = 'is_active'
        super().save_model(request, obj, form, change)
        if change and field in form.changed_data and form.cleaned_data.get(field):
            obj.approving_user = request.user
        elif form.cleaned_data.get(field):
            obj.approving_user = request.user
        obj.save()
    
    class Media:
        css = {
            'all': ('css/admin_style.css',)
        }

#===================================================================================================

@admin.register(Pictures)
class PicturesAdmin(admin.ModelAdmin):
    list_display =('media_type', 'main_img', 'register_date', 'is_active')
    list_editable = ['is_active',]
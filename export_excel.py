
not_wanted =['display_image', 'student_course', 'placement', 'approving_user']
class ExportExcelAction:
    @classmethod
    def generate_header(cls, admin, model, search_fields):
        def default_format(value):
            return value.replace('_', ' ').upper()
        
        header = []
        for field_display in search_fields:
            if field_display not in not_wanted:
                is_model_field = field_display in [f.name for f in model._meta.fields]
                rank_field = hasattr(admin, field_display)
                if is_model_field:
                    field = model._meta.get_field(field_display)
                    field_name = getattr(field, 'verbose_name', field_display)
                    header.append(default_format(field_name))
                elif rank_field:
                    field = getattr(admin, field_display)
                    field_name = getattr(field, 'short_description', default_format(field_display))
                    header.append(default_format(field_name))
                else:
                    header.append(default_format(field_display))
        return header
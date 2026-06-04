from django.apps import AppConfig

class EducationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.education'
    verbose_name = 'ترم ها وهزینه ها'


    def ready(self):
        from django.db.models.signals import post_save
        from django.dispatch import receiver
        from django.apps import apps

        @receiver(post_save, sender=apps.get_model('education', 'Term'))
        def create_new_term_for_students(sender, instance, created, **kwargs):
            if created and instance.term_parent:
                Student = apps.get_model('student', 'Student')
                for student in Student.objects.filter(term=instance.term_parent):
                    if not Student.objects.filter(user=student.user, term=instance).exists():
                        Student.objects.create(user=student.user, term=instance, placement=student.placement)
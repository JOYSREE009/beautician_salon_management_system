from django.apps import AppConfig

class SalonConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'salon'

    def ready(self):
        # Automatically create default admin
        from .utils.create_default_admin import create_default_admin
        create_default_admin()
# salon/utils/create_default_admin.py
from django.conf import settings
from django.contrib.auth import get_user_model

User = get_user_model()  # <-- use your custom User model

def create_default_admin():
    # Only create if it doesn't exist
    if not User.objects.filter(email=settings.DEFAULT_ADMIN_EMAIL).exists():
        User.objects.create_superuser(
            username=settings.DEFAULT_ADMIN_EMAIL,   # or a required field in your User model
            email=settings.DEFAULT_ADMIN_EMAIL,
            password=settings.DEFAULT_ADMIN_PASSWORD
        )
        print(f"Superuser {settings.DEFAULT_ADMIN_EMAIL} created.")
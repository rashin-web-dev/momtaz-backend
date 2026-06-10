"""Reproduce the admin /admin/course/course/ 500 error and capture the full traceback."""
import os
import sys
import traceback

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'momtaz.settings')

import django
django.setup()

from django.test import Client
from apps.accounts.models import CustomUser

admin_user, created = CustomUser.objects.get_or_create(
    mobile_number='09120000000',
    defaults={
        'name': 'A',
        'family': 'D',
        'is_superuser': True,
        'rank': 'Admin',
        'is_active': True,
        'national_id': '0000000000',
    },
)
admin_user.set_password('admin1234')
admin_user.is_superuser = True
admin_user.is_active = True
admin_user.rank = 'Admin'
admin_user.save()

client = Client()
client.force_login(admin_user)

try:
    response = client.get('/admin/course/course/')
except Exception:
    traceback.print_exc()
    sys.exit(1)

print('STATUS:', response.status_code)
if response.status_code != 200:
    print('CONTENT:')
    print(response.content.decode('utf-8', errors='replace')[:5000])
else:
    print('OK - length:', len(response.content))

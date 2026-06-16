import os,django
os.environ.setdefault("DJANGO_SETTINGS_MODULE","movie_drashya_director.settings"); django.setup()
from accounts.models import User
email=os.environ.get("DJANGO_SUPERUSER_EMAIL","admin@moviedrashya.ai"); password=os.environ.get("DJANGO_SUPERUSER_PASSWORD","Admin@12345")
if not User.objects.filter(email=email).exists(): User.objects.create_superuser(username="admin",email=email,password=password,full_name="Dev Patel",role="admin"); print(f"Created superuser: {email}")
else: print(f"Superuser already exists: {email}")

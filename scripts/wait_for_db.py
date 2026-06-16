import os,time,django
from django.db import connections
from django.db.utils import OperationalError
os.environ.setdefault("DJANGO_SETTINGS_MODULE","movie_drashya_director.settings"); django.setup()
for _ in range(30):
    try: connections["default"].cursor(); print("Database is ready."); break
    except OperationalError: print("Waiting for database..."); time.sleep(1)

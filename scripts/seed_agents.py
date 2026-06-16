import os,django
from django.core.management import call_command
os.environ.setdefault("DJANGO_SETTINGS_MODULE","movie_drashya_director.settings"); django.setup(); call_command("seed_movie_agents")

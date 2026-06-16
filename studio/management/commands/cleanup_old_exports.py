from django.core.management.base import BaseCommand
from studio.models import Export
class Command(BaseCommand):
    help="Clean export records with missing files."
    def handle(self,*a,**k):
        deleted=0
        for e in Export.objects.all():
            if e.file and not e.file.storage.exists(e.file.name): e.delete(); deleted+=1
        self.stdout.write(self.style.SUCCESS(f"Cleaned {deleted} stale export records."))

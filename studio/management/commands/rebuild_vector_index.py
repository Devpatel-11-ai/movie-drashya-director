from django.core.management.base import BaseCommand
from studio.models import Document
from studio.rag.vector_store import get_vector_store
class Command(BaseCommand):
    help="Rebuild in-memory vector index."
    def handle(self,*a,**k):
        count=0
        for d in Document.objects.all().iterator(): get_vector_store().add_text(d.embedding_id or str(d.public_id), d.text, {"citation":d.citation}); count+=1
        self.stdout.write(self.style.SUCCESS(f"Rebuilt vector index with {count} chunks."))

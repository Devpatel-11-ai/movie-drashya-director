from core.utils import file_sha256
from studio.models import Document
from studio.rag.chunking import chunk_text
from studio.rag.citations import citation_for_document
from studio.rag.loaders import load_text_from_file
from studio.rag.vector_store import get_vector_store

class RAGIngestionService:
    def ingest_upload(self, upload) -> int:
        text=load_text_from_file(upload.file.path); chunks=chunk_text(text); upload.checksum=file_sha256(upload.file.path); upload.size_bytes=upload.file.size
        count=0
        for i,chunk in enumerate(chunks):
            doc=Document.objects.create(upload=upload,title=upload.original_name,text=chunk,chunk_index=i,embedding_id=f"{upload.public_id}:{i}",citation=citation_for_document(upload.original_name,i))
            get_vector_store().add_text(doc.embedding_id,chunk,{"citation":doc.citation,"upload_id":upload.id}); count+=1
        upload.processed=True; upload.save(update_fields=["checksum","size_bytes","processed","updated_at"]); return count

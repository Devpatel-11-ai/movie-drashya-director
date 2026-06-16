from dataclasses import dataclass
from studio.rag.embeddings import embed_text

@dataclass(slots=True)
class VectorRecord:
    id: str; text: str; metadata: dict; vector: list[float]

class InMemoryVectorStore:
    def __init__(self): self.records=[]
    def add_text(self, record_id, text, metadata=None): self.records.append(VectorRecord(record_id,text,metadata or {},embed_text(text)))
    def search(self, query, limit=5):
        q=embed_text(query); scored=[(sum(a*b for a,b in zip(q,r.vector)),r) for r in self.records]
        return [r for _,r in sorted(scored,key=lambda x:x[0],reverse=True)[:limit]]
_default_store=InMemoryVectorStore()
def get_vector_store(): return _default_store

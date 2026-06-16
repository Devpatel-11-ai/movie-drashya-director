from studio.rag.vector_store import get_vector_store
def retrieve_context(query: str, limit: int=5): return [{"text":r.text,"metadata":r.metadata,"id":r.id} for r in get_vector_store().search(query,limit)]

def chunk_text(text: str, chunk_size: int=900, overlap: int=120) -> list[str]:
    words=text.split(); chunks=[]; start=0
    while start < len(words):
        end=min(start+chunk_size,len(words)); chunks.append(" ".join(words[start:end]));
        if end==len(words): break
        start=max(0,end-overlap)
    return chunks

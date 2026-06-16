import hashlib, math
def embed_text(text: str, dimensions: int=64) -> list[float]:
    d=hashlib.sha256(text.encode()).digest(); vals=[(d[i%len(d)]/255)*2-1 for i in range(dimensions)]; norm=math.sqrt(sum(v*v for v in vals)) or 1; return [v/norm for v in vals]

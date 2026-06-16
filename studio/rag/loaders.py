from pathlib import Path
def load_text_from_file(path):
    p=Path(path); suffix=p.suffix.lower()
    if suffix in {".txt",".md"}: return p.read_text(encoding="utf-8", errors="ignore")
    if suffix==".pdf":
        from pypdf import PdfReader
        return "\n".join(page.extract_text() or "" for page in PdfReader(str(p)).pages)
    if suffix==".docx":
        from docx import Document
        return "\n".join(paragraph.text for paragraph in Document(str(p)).paragraphs)
    return f"Unsupported preview-only file: {p.name}"

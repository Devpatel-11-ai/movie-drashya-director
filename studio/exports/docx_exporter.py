from pathlib import Path
from docx import Document
from studio.exports.markdown_exporter import build_markdown

def export_project_docx(project, output_path):
    out=Path(output_path); out.parent.mkdir(parents=True, exist_ok=True)
    doc=Document(); doc.add_heading(project.title,1); doc.add_paragraph("Designed & Developed by Dev Patel")
    for line in build_markdown(project).splitlines():
        if line.startswith("# "): continue
        if line.startswith("## "): doc.add_heading(line.replace("## ",""),2)
        elif line.startswith("### "): doc.add_heading(line.replace("### ",""),3)
        else: doc.add_paragraph(line)
    doc.save(out); return out

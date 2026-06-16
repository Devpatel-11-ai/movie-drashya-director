from pathlib import Path
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from studio.exports.markdown_exporter import build_markdown

def export_project_pdf(project, output_path):
    out=Path(output_path); out.parent.mkdir(parents=True, exist_ok=True)
    pdf=canvas.Canvas(str(out), pagesize=letter); _,h=letter; y=h-72
    pdf.setTitle(project.title); pdf.setFont("Helvetica-Bold",16); pdf.drawString(72,y,project.title[:70]); y-=28; pdf.setFont("Helvetica",9)
    for line in build_markdown(project).splitlines():
        if y<72: pdf.showPage(); y=h-72; pdf.setFont("Helvetica",9)
        pdf.drawString(72,y,line[:110]); y-=14
    pdf.save(); return out

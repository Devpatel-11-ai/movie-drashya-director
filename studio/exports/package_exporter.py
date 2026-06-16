from pathlib import Path
from django.conf import settings
from studio.exports.docx_exporter import export_project_docx
from studio.exports.markdown_exporter import build_markdown
from studio.exports.pdf_exporter import export_project_pdf
class PackageExporter:
    def __init__(self, project):
        self.project=project; self.base_dir=Path(settings.MEDIA_ROOT)/"exports"/str(project.public_id); self.base_dir.mkdir(parents=True, exist_ok=True)
    def export_markdown(self): p=self.base_dir/"production-package.md"; p.write_text(build_markdown(self.project),encoding="utf-8"); return p
    def export_pdf(self): return export_project_pdf(self.project,self.base_dir/"production-package.pdf")
    def export_docx(self): return export_project_docx(self.project,self.base_dir/"production-package.docx")

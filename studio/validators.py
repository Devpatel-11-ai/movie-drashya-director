from pathlib import Path
from django.core.exceptions import ValidationError
from core.constants import SUPPORTED_UPLOAD_EXTENSIONS
def validate_supported_upload(file):
    ext=Path(file.name).suffix.lower()
    if ext not in SUPPORTED_UPLOAD_EXTENSIONS: raise ValidationError(f"Unsupported file type: {ext}")

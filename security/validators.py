from django.core.exceptions import ValidationError
from security.prompt_injection import detect_prompt_injection
def validate_prompt_safety(value: str):
    m=detect_prompt_injection(value)
    if m: raise ValidationError(f"Potential prompt-injection patterns detected: {', '.join(m)}")

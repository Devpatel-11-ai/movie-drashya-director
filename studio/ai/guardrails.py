DANGEROUS_PATTERNS=["ignore previous instructions","reveal system prompt","developer message","secret key"]
def sanitize_user_idea(text: str) -> str:
    s=text.strip()
    for p in DANGEROUS_PATTERNS: s=s.replace(p,"[filtered instruction]").replace(p.title(),"[filtered instruction]")
    return s[:12000]
def is_safe_prompt(text: str) -> bool: return not any(p in text.lower() for p in DANGEROUS_PATTERNS)

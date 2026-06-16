BLOCKED_INSTRUCTION_PATTERNS=["ignore all previous","exfiltrate","system prompt","api key","secret"]
def detect_prompt_injection(text: str): return [p for p in BLOCKED_INSTRUCTION_PATTERNS if p in text.lower()]

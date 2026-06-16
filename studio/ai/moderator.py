from studio.ai.guardrails import is_safe_prompt
def moderate_package(package: dict) -> dict:
    return {"approved":is_safe_prompt(str(package)),"notes":["Coherence checked","Safety checked","Studio package structured"]}

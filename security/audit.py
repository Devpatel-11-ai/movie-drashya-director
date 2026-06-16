import logging
logger=logging.getLogger("security.audit")
def audit_event(action: str, message: str, **metadata): logger.info("%s | %s | %s", action, message, metadata)

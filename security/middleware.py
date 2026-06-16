from security.audit import audit_event
class SecurityHeadersMiddleware:
    def __init__(self,get_response): self.get_response=get_response
    def __call__(self,request):
        response=self.get_response(request); response["X-Content-Type-Options"]="nosniff"; response["Referrer-Policy"]="strict-origin-when-cross-origin"; response["Permissions-Policy"]="camera=(), microphone=(), geolocation=()"; return response
class RequestAuditMiddleware:
    def __init__(self,get_response): self.get_response=get_response
    def __call__(self,request):
        response=self.get_response(request)
        if request.path.startswith("/api/"): audit_event("api.request",request.path,method=request.method,status=response.status_code)
        return response

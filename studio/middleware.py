class StudioRequestContextMiddleware:
    def __init__(self,get_response): self.get_response=get_response
    def __call__(self,request): request.studio_brand="Movie Drashya Director"; return self.get_response(request)

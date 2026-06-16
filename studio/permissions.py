from rest_framework.permissions import BasePermission
class IsProjectOwner(BasePermission):
    def has_object_permission(self,request,view,obj):
        owner=getattr(obj,"owner",None) or getattr(getattr(obj,"project",None),"owner",None); return owner==request.user

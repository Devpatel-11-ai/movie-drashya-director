from django.contrib.auth.mixins import LoginRequiredMixin
class OwnerRequiredMixin(LoginRequiredMixin):
    owner_field = "owner"
    def get_queryset(self):
        queryset = super().get_queryset()
        return queryset.filter(**{self.owner_field: self.request.user})

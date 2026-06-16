from django.contrib.auth import login, logout
from django.contrib.auth.views import LoginView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView
from accounts.forms import LoginForm, RegisterForm

class RegisterView(CreateView):
    template_name="auth/register.html"; form_class=RegisterForm; success_url=reverse_lazy("studio:dashboard")
    def form_valid(self, form):
        response=super().form_valid(form); login(self.request, self.object); return response

class MovieLoginView(LoginView):
    template_name="auth/login.html"; authentication_form=LoginForm; redirect_authenticated_user=True

class AccountSettingsView(TemplateView):
    template_name="dashboard/settings.html"

def logout_view(request):
    logout(request); return redirect("landing")

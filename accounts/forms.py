from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from accounts.models import User

class RegisterForm(UserCreationForm):
    full_name=forms.CharField(max_length=150, required=True)
    email=forms.EmailField(required=True)
    class Meta:
        model=User
        fields=["full_name","username","email","company_name","password1","password2"]
    def save(self, commit=True):
        user=super().save(commit=False)
        user.email=self.cleaned_data["email"].lower()
        user.full_name=self.cleaned_data["full_name"]
        if commit: user.save()
        return user

class LoginForm(AuthenticationForm):
    username=forms.EmailField(label="Email")

class ProfileForm(forms.ModelForm):
    class Meta:
        model=User
        fields=["full_name","company_name","avatar"]

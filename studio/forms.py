from django import forms
from studio.models import Project, Upload

class ProjectForm(forms.ModelForm):
    class Meta:
        model=Project
        fields=["title","idea","genre","language","target_audience"]
        widgets={"idea": forms.Textarea(attrs={"rows":7,"placeholder":"Describe your movie universe, plot, tone, audience, and visual style..."})}

class UploadForm(forms.ModelForm):
    class Meta:
        model=Upload
        fields=["file"]

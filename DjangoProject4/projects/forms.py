from django import forms
from . import models

class ProjectForm(forms.ModelForm):
    class Meta:
        model = models.Projects
        fields = ['title']




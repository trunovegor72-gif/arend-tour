from django import forms

from .models import Equipment


class PhotoForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = ["image"]

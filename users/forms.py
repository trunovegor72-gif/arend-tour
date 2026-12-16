from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import User


class EmailMixin:
    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Эта почта уже используется.")
        return email


class RegistrationForm(EmailMixin, UserCreationForm):
    email = forms.EmailField(label="Электронная почта")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ["username", "email", "display_name"]
        labels = {"username": "Логин"}
        help_texts = {"username": ""}


class ProfileForm(EmailMixin, forms.ModelForm):
    email = forms.EmailField(label="Электронная почта")

    class Meta:
        model = User
        fields = ["display_name", "email"]

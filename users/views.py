from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView

from arend.mixins import DataMixin

from .forms import ProfileForm, RegistrationForm


class Register(DataMixin, CreateView):
    form_class = RegistrationForm
    title = "Регистрация"
    template_name = "form.html"
    extra_context = {"button": "Зарегистрироваться"}
    success_url = reverse_lazy("registered")


class Profile(LoginRequiredMixin, DataMixin, UpdateView):
    form_class = ProfileForm
    title = "Мой профиль"
    template_name = "profile.html"
    success_url = reverse_lazy("profile")

    def get_object(self):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, "Профиль обновлён.")
        return super().form_valid(form)

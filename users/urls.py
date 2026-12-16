from django.urls import include, path
from django.views.generic import TemplateView

from .views import Profile, Register

urlpatterns = [
    path("register/", Register.as_view(), name="register"),
    path("registered/", TemplateView.as_view(
        template_name="registration/registered.html",
        extra_context={"title": "Регистрация завершена"},
    ), name="registered"),
    path("profile/", Profile.as_view(), name="profile"),
    path("", include("django.contrib.auth.urls")),
]

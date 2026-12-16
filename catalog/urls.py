from django.urls import path

from . import views

app_name = "catalog"
urlpatterns = [
    path("", views.catalog, name="list"),
    path("<str:slug>/photo/", views.photo, name="photo"),
    path("<str:slug>/", views.detail, name="detail"),
]

from django.urls import path

from . import views

app_name = "rentals"
urlpatterns = [
    path("stats/", views.stats, name="stats"),
    path("", views.rentals, name="list"),
    path("new/", views.create, name="create"),
    path("<int:pk>/edit/", views.edit, name="edit"),
    path("<int:pk>/cancel/", views.cancel, name="cancel"),
    path("<int:pk>/", views.detail, name="detail"),
]

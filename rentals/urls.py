from django.urls import path

from . import views

app_name = "rentals"
urlpatterns = [
    path("", views.rentals, name="list"),
    path("<int:pk>/", views.detail, name="detail"),
]

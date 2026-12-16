from django.urls import path

from . import views

app_name = "rentals"
urlpatterns = [
    path("", views.RentalList.as_view(), name="list"),
    path("stats/", views.stats, name="stats"),
    path("new/", views.RentalCreate.as_view(), name="create"),
    path("<int:pk>/edit/", views.RentalUpdate.as_view(), name="edit"),
    path("<int:pk>/cancel/", views.cancel, name="cancel"),
    path("<int:pk>/", views.RentalDetail.as_view(), name="detail"),
]

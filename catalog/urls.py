from django.urls import path

from . import views

app_name = "catalog"
urlpatterns = [
    path("", views.catalog, name="list"),
    path("<int:pk>/", views.detail, name="detail"),
]

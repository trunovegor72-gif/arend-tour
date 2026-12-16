from django.contrib import admin
from django.urls import include, path

from catalog.views import home

urlpatterns = [
    path("", home, name="home"),
    path("catalog/", include("catalog.urls")),
    path("rentals/", include("rentals.urls")),
    path("admin/", admin.site.urls),
]

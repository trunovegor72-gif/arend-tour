from django.conf import settings
from django.contrib import admin
from django.urls import include, path

from catalog.views import home

urlpatterns = [
    path("", home, name="home"),
    path("catalog/", include("catalog.urls")),
    path("rentals/", include("rentals.urls")),
    path("admin/", admin.site.urls),
]

if "debug_toolbar" in settings.INSTALLED_APPS:
    from debug_toolbar.toolbar import debug_toolbar_urls
    urlpatterns += debug_toolbar_urls()

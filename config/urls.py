from django.conf import settings
from django.urls import include, path

from config.views import health

urlpatterns = [
    path("health/", health, name="health"),
    path("", include("reflink.accounts.entrypoints.urls")),
    path("", include("reflink.vacancies.entrypoints.urls")),
]

if settings.DEBUG_TOOLBAR_ENABLED:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += debug_toolbar_urls()

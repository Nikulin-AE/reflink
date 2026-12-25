from django.urls import include, path

from config.views import health

urlpatterns = [
    path("health/", health, name="health"),
    path("", include("reflink.accounts.entrypoints.urls")),
    path("", include("reflink.vacancies.entrypoints.urls")),
]

from django.urls import path

from reflink.vacancies.entrypoints.views import search

urlpatterns = [
    path("", search, name="search"),
]

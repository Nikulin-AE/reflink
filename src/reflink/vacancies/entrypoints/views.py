from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from reflink.bootstrap import vacancy_queries
from reflink.vacancies.views import SearchQuery, search_vacancies

ALLOWED_CARD_TYPES = {"all", "aggregated", "employee"}


def _query_value(request: HttpRequest, key: str, default: str = "") -> str:
    value = request.GET.get(key, default)
    if isinstance(value, str):
        return value.strip()
    return default


def search(request: HttpRequest) -> HttpResponse:
    card_type = _query_value(request, "card_type", "all")
    if card_type not in ALLOWED_CARD_TYPES:
        card_type = "all"
    query = SearchQuery(
        company=_query_value(request, "company"),
        title=_query_value(request, "title"),
        card_type=card_type,
    )
    cards = search_vacancies(vacancy_queries(), query)
    return render(
        request,
        "vacancies/search.html",
        {
            "query": query,
            "cards": cards,
        },
    )

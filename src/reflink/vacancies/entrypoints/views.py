from __future__ import annotations

from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from reflink.vacancies.adapters.queries import DjangoVacancyQueries
from reflink.vacancies.views import build_search_query, search_filters, search_vacancies


def search(request: HttpRequest) -> HttpResponse:
    query = build_search_query(
        company=request.GET.get("company", ""),
        specializations=request.GET.getlist("specialization"),
        skills=request.GET.getlist("skill"),
        skill_match=request.GET.get("skill_match", "or"),
    )
    cards = search_vacancies(DjangoVacancyQueries(), query)
    return render(
        request,
        "vacancies/search.html",
        {
            "query": query,
            "cards": cards,
            "filters": search_filters(),
        },
    )

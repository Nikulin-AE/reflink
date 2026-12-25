from __future__ import annotations

from reflink.vacancies.views import SearchQuery, VacancyCard, VacancyQueries


class DjangoVacancyQueries(VacancyQueries):
    def search(self, query: SearchQuery) -> list[VacancyCard]:
        return []

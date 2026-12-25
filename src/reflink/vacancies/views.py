from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class SearchQuery:
    company: str = ""
    title: str = ""
    card_type: str = "all"


@dataclass(frozen=True)
class VacancyCard:
    company: str
    title: str
    card_type: str


class VacancyQueries(Protocol):
    def search(self, query: SearchQuery) -> list[VacancyCard]: ...


def search_vacancies(queries: VacancyQueries, query: SearchQuery) -> list[VacancyCard]:
    return queries.search(query)

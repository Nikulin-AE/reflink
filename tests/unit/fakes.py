from __future__ import annotations

from reflink.service_layer.unit_of_work import AbstractUnitOfWork
from reflink.vacancies.views import SearchQuery, VacancyCard, VacancyQueries


class FakeUnitOfWork(AbstractUnitOfWork):
    def __init__(self) -> None:
        self.committed = False
        self.rolled_back = False

    def _commit(self) -> None:
        self.committed = True

    def rollback(self) -> None:
        if not self.committed:
            self.rolled_back = True


class FakeVacancyQueries(VacancyQueries):
    def __init__(self, cards: list[VacancyCard] | None = None) -> None:
        self.cards = cards or []
        self.last_query: SearchQuery | None = None

    def search(self, query: SearchQuery) -> list[VacancyCard]:
        self.last_query = query
        return list(self.cards)

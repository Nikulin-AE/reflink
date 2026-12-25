from __future__ import annotations

from reflink.adapters.unit_of_work import DjangoUnitOfWork
from reflink.service_layer.unit_of_work import AbstractUnitOfWork
from reflink.vacancies.adapters.queries import DjangoVacancyQueries
from reflink.vacancies.views import VacancyQueries


def unit_of_work() -> AbstractUnitOfWork:
    return DjangoUnitOfWork()


def vacancy_queries() -> VacancyQueries:
    return DjangoVacancyQueries()

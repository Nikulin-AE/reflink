from datetime import UTC, datetime

import pytest

from reflink.vacancies.domain.catalog import (
    known_skills,
    known_specializations,
    known_work_formats,
)
from reflink.vacancies.domain.errors import InvalidVacancy
from reflink.vacancies.domain.model import EmployeeVacancy, collapse_key
from reflink.vacancies.views import (
    SearchQuery,
    VacancyCard,
    build_search_query,
    search_vacancies,
)
from tests.unit.fakes import FakeVacancyQueries


def test_search_vacancies_returns_query_results() -> None:
    card = VacancyCard(company="Mindbox", title="Python", card_type="aggregated")
    queries = FakeVacancyQueries([card])
    query = SearchQuery(company="Mindbox")

    result = search_vacancies(queries, query)

    assert result == [card]
    assert queries.last_query == query


def test_build_search_query_keeps_known_filters() -> None:
    query = build_search_query(
        company=" Mindbox ",
        specializations=["backend", "unknown", "backend"],
        skills=["python", "nope", "django"],
        skill_match="and",
    )

    assert query.company == "Mindbox"
    assert query.specializations == ("backend",)
    assert query.skills == ("python", "django")
    assert query.skill_match == "and"


def test_known_catalog_filters_drop_unknown_slugs() -> None:
    assert known_specializations(["frontend", "missing"]) == ("frontend",)
    assert known_skills(["react", "missing"]) == ("react",)
    assert known_work_formats(["remote", "hybrid", "missing"]) == (
        "remote",
        "hybrid",
    )


def test_collapse_key_trims_and_casefolds() -> None:
    assert collapse_key("  Mindbox ", "Python") == ("mindbox", "python")
    assert collapse_key("Сбер", "Аналитик") != collapse_key("Сбербанк", "Аналитик")


def test_employee_vacancy_requires_catalog_specialization() -> None:
    with pytest.raises(InvalidVacancy):
        EmployeeVacancy.publish(
            referrer_username="anna_mb",
            company="Mindbox",
            title="Python-разработчик",
            description="Описание",
            specialization="unknown",
            skills=("python",),
            work_formats=("remote",),
            published_at=datetime(2026, 12, 26, tzinfo=UTC),
        )


def test_employee_vacancy_keeps_several_work_formats() -> None:
    vacancy = EmployeeVacancy.publish(
        referrer_username="anna_mb",
        company="Mindbox",
        title="Python-разработчик",
        description="Описание",
        specialization="backend",
        skills=("python",),
        work_formats=("remote", "hybrid", "remote"),
        published_at=datetime(2026, 12, 26, tzinfo=UTC),
    )

    assert vacancy.work_formats == ("remote", "hybrid")

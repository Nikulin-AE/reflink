from __future__ import annotations

from datetime import UTC, datetime, timedelta

import pytest

from reflink.vacancies.adapters.models import (
    AggregatedVacancyModel,
    EmployeeVacancyModel,
)
from reflink.vacancies.adapters.queries import DjangoVacancyQueries
from reflink.vacancies.adapters.seed import seed_vacancies
from reflink.vacancies.domain.model import collapse_key
from reflink.vacancies.views import build_search_query


def _employee(**overrides: object) -> EmployeeVacancyModel:
    company = str(overrides.get("company", "Mindbox"))
    title = str(overrides.get("title", "Python-разработчик"))
    company_key, title_key = collapse_key(company, title)
    values = {
        "referrer_username": "anna_mb",
        "company": company,
        "title": title,
        "company_key": company_key,
        "title_key": title_key,
        "description": "Описание",
        "specialization": "backend",
        "skills": ["python", "django"],
        "work_formats": ["remote", "hybrid"],
        "published_at": datetime(2026, 12, 26, 10, 0, tzinfo=UTC),
    }
    values.update(overrides)
    return EmployeeVacancyModel.objects.create(**values)


def _aggregated(**overrides: object) -> AggregatedVacancyModel:
    company = str(overrides.get("company", "Simbirsoft"))
    title = str(overrides.get("title", "Java-разработчик"))
    company_key, title_key = collapse_key(company, title)
    values = {
        "source": "Simbirsoft",
        "source_url": "https://www.simbirsoft.com/career/friends/",
        "company": company,
        "title": title,
        "company_key": company_key,
        "title_key": title_key,
        "description": "Описание",
        "specialization": "backend",
        "skills": ["java", "spring"],
        "work_formats": ["hybrid", "office"],
        "source_reward": "50 000 ₽",
        "checked_on": datetime(2026, 12, 25, 12, 0, tzinfo=UTC),
        "transfer_method": "форма",
        "program_requirements": "кандидат знает о рекомендации",
        "published_at": datetime(2026, 12, 26, 9, 0, tzinfo=UTC),
    }
    values.update(overrides)
    return AggregatedVacancyModel.objects.create(**values)


@pytest.mark.django_db
def test_search_returns_newest_first_and_collapses_employee_cards() -> None:
    older = datetime(2026, 12, 26, 8, 0, tzinfo=UTC)
    newer = older + timedelta(hours=2)
    _employee(referrer_username="anna_mb", published_at=older)
    _employee(referrer_username="ivan_mb", published_at=newer)
    _aggregated(published_at=older + timedelta(hours=1))

    cards = DjangoVacancyQueries().search(build_search_query())

    assert [card.title for card in cards] == ["Python-разработчик", "Java-разработчик"]
    employee = cards[0]
    assert employee.card_type == "employee"
    assert employee.usernames == ("anna_mb", "ivan_mb")
    assert cards[1].card_type == "aggregated"
    assert cards[1].usernames == ("reflink",)


@pytest.mark.django_db
def test_search_filters_by_specialization_and_skills() -> None:
    _employee(skills=["python", "django"], specialization="backend")
    _aggregated(
        title="Frontend-разработчик",
        specialization="frontend",
        skills=["javascript", "react"],
    )
    queries = DjangoVacancyQueries()

    backend = queries.search(build_search_query(specializations=["backend"]))
    assert [card.title for card in backend] == ["Python-разработчик"]

    any_skill = queries.search(build_search_query(skills=["python", "react"]))
    assert {card.title for card in any_skill} == {
        "Python-разработчик",
        "Frontend-разработчик",
    }

    both_skills = queries.search(
        build_search_query(skills=["python", "django"], skill_match="and")
    )
    assert [card.title for card in both_skills] == ["Python-разработчик"]


@pytest.mark.django_db
def test_search_keeps_sber_and_sberbank_apart() -> None:
    _employee(company="Сбер", title="Аналитик", referrer_username="one")
    _employee(company="Сбербанк", title="Аналитик", referrer_username="two")

    cards = DjangoVacancyQueries().search(build_search_query())

    assert {card.company for card in cards} == {"Сбер", "Сбербанк"}


@pytest.mark.django_db
def test_seed_vacancies_is_idempotent() -> None:
    first = seed_vacancies()
    second = seed_vacancies()

    assert first[0] > 0
    assert first[1] > 0
    assert second == (0, 0)
    cards = DjangoVacancyQueries().search(build_search_query())
    assert len(cards) >= 8
    assert any(card.work_formats == ("remote", "hybrid") for card in cards)

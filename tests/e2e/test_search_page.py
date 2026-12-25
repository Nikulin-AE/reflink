from typing import cast

import pytest
from django.http import HttpResponse
from django.test import Client

from reflink.vacancies.adapters.seed import seed_vacancies


@pytest.mark.django_db
def test_guest_can_open_search() -> None:
    response = cast(HttpResponse, Client().get("/"))
    assert response.status_code == 200
    content = response.content.decode()
    assert "Поиск вакансий" in content
    assert "Компания" in content
    assert "Название" not in content
    assert "Тип карточки" not in content
    assert "Специализации" in content
    assert "Навыки" in content
    assert "Исключить" not in content
    assert "Вакансий пока нет" in content
    assert "Войти" in content
    assert "оплат" not in content.lower()


@pytest.mark.django_db
def test_guest_can_filter_seeded_vacancies_by_specialization_and_skill() -> None:
    seed_vacancies()
    client = Client()

    listing = cast(HttpResponse, client.get("/"))
    listing_html = listing.content.decode()
    assert listing.status_code == 200
    assert "Python-разработчик" in listing_html
    assert "Java-разработчик" in listing_html
    assert "anna_mb" in listing_html
    assert "ivan_mb" in listing_html
    assert "Удалённо" in listing_html
    assert "Гибрид" in listing_html
    assert "Условие источника:" in listing_html
    assert "Вакансий пока нет" not in listing_html

    backend = cast(
        HttpResponse,
        client.get("/", {"specialization": "backend", "skill": "python"}),
    )
    backend_html = backend.content.decode()
    assert "Python-разработчик" in backend_html
    assert "Java-разработчик" not in backend_html
    assert "Frontend-разработчик" not in backend_html

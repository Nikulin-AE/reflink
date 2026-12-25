from typing import cast

import pytest
from django.http import HttpResponse
from django.test import Client


@pytest.mark.django_db
def test_guest_can_open_search() -> None:
    response = cast(HttpResponse, Client().get("/"))
    assert response.status_code == 200
    content = response.content.decode()
    assert "Поиск вакансий" in content
    assert "Компания" in content
    assert "Название" in content
    assert "Агрегация" in content
    assert "Сотрудник" in content
    assert "Вакансий пока нет" in content
    assert "оплат" not in content.lower()

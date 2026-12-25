from __future__ import annotations

import re
from typing import cast
from uuid import uuid4

import pytest
from django.core import mail
from django.http import HttpResponse
from django.test import Client
from pytest_django.fixtures import DjangoCaptureOnCommitCallbacks

from reflink.accounts.adapters.models import AccountModel


def _code_from_outbox() -> str:
    match = re.search(r"Код входа: (\d{6})", str(mail.outbox[-1].body))
    assert match is not None
    return match.group(1)


@pytest.mark.django_db
def test_guest_sees_search_and_login_link() -> None:
    response = cast(HttpResponse, Client().get("/"))
    content = response.content.decode()
    assert response.status_code == 200
    assert "Поиск вакансий" in content
    assert "Войти" in content
    assert "Кабинет" not in content


@pytest.mark.django_db
def test_cabinet_requires_login() -> None:
    response = cast(HttpResponse, Client().get("/cabinet/"))
    assert response.status_code == 302
    assert response["Location"].startswith("/login/")


@pytest.mark.django_db
def test_login_page_has_no_password() -> None:
    response = cast(HttpResponse, Client().get("/login/"))
    content = response.content.decode().lower()
    assert response.status_code == 200
    assert "пароль" in content
    assert 'type="password"' not in content
    assert "sms" not in content


@pytest.mark.django_db
def test_email_otp_login_opens_cabinet(
    django_capture_on_commit_callbacks: DjangoCaptureOnCommitCallbacks,
) -> None:
    client = Client()
    email = f"otp-{uuid4()}@example.com"

    with django_capture_on_commit_callbacks(execute=True):
        requested = client.post("/login/", {"email": email})
    assert requested.status_code == 302
    code = _code_from_outbox()

    verified = client.post("/login/code/", {"code": code})
    assert verified.status_code == 302
    assert verified["Location"] == "/cabinet/"

    cabinet = cast(HttpResponse, client.get("/cabinet/"))
    assert cabinet.status_code == 200
    assert email in cabinet.content.decode()

    search = cast(HttpResponse, client.get("/"))
    assert "Выйти" in search.content.decode()
    assert "Кабинет" in search.content.decode()


@pytest.mark.django_db
def test_otp_and_google_open_the_same_account(
    monkeypatch: pytest.MonkeyPatch,
    django_capture_on_commit_callbacks: DjangoCaptureOnCommitCallbacks,
) -> None:
    email = f"same-{uuid4()}@example.com"
    client = Client()
    with django_capture_on_commit_callbacks(execute=True):
        client.post("/login/", {"email": email})
    client.post("/login/code/", {"code": _code_from_outbox()})
    first = AccountModel.objects.get(email=email)
    client.post("/logout/")

    monkeypatch.setattr(
        "reflink.accounts.entrypoints.views.finish_google_login",
        lambda request: email,
    )
    google = client.get("/login/google/callback/")
    assert google.status_code == 302
    second = AccountModel.objects.get(email=email)
    assert first.id == second.id
    assert AccountModel.objects.filter(email=email).count() == 1

    cabinet = cast(HttpResponse, client.get("/cabinet/"))
    assert cabinet.status_code == 200
    assert email in cabinet.content.decode()

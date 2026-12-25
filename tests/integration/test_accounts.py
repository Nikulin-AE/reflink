from __future__ import annotations

from uuid import uuid4

import pytest
from django.core import mail
from django.test import Client
from pytest_django.fixtures import DjangoCaptureOnCommitCallbacks

from reflink.accounts.adapters.models import AccountModel
from reflink.accounts.adapters.otp_store import RedisOtpStore
from reflink.accounts.adapters.repository import DjangoAccountRepository
from reflink.accounts.domain.errors import AccountAlreadyExists
from reflink.accounts.domain.model import Account
from reflink.accounts.service_layer.ports import OtpChallenge
from reflink.adapters.unit_of_work import DjangoUnitOfWork


@pytest.mark.django_db
def test_account_repository_enforces_one_email() -> None:
    repo = DjangoAccountRepository()
    first = Account.register("user@example.com")
    repo.add(first)

    with pytest.raises(AccountAlreadyExists):
        repo.add(Account.register("user@example.com"))

    loaded = repo.get_by_email("user@example.com")
    assert loaded is not None
    assert loaded.id == first.id


@pytest.mark.django_db(transaction=True)
def test_uow_persists_account_on_commit() -> None:
    account = Account.register("commit@example.com")
    with DjangoUnitOfWork() as uow:
        uow.accounts.add(account)
        uow.commit()

    assert AccountModel.objects.filter(email="commit@example.com").exists()


@pytest.mark.django_db
def test_redis_otp_store_keeps_hash_not_code() -> None:
    store = RedisOtpStore()
    email = f"otp-{uuid4()}@example.com"
    store.save(
        email,
        OtpChallenge(code_hash="abc123", attempts=0, sent_at=1.0),
        ttl_seconds=60,
    )

    loaded = store.get(email)
    assert loaded is not None
    assert loaded.code_hash == "abc123"
    store.delete(email)
    assert store.get(email) is None


@pytest.mark.django_db
def test_login_code_request_sends_email(
    django_capture_on_commit_callbacks: DjangoCaptureOnCommitCallbacks,
) -> None:
    client = Client()
    email = f"mail-{uuid4()}@example.com"

    with django_capture_on_commit_callbacks(execute=True):
        response = client.post("/login/", {"email": email})

    assert response.status_code == 302
    assert response["Location"] == "/login/code/"
    assert len(mail.outbox) == 1
    assert email in mail.outbox[0].to
    assert "Код входа:" in mail.outbox[0].body


@pytest.mark.django_db
def test_mark_operator_command_creates_operator() -> None:
    from django.core.management import call_command

    email = f"ops-{uuid4()}@example.com"
    call_command("mark_operator", email)

    account = AccountModel.objects.get(email=email)
    assert account.is_operator is True

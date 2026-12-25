from __future__ import annotations

from uuid import UUID

from django.db import IntegrityError, transaction

from reflink.accounts.adapters.mappers import to_domain
from reflink.accounts.adapters.models import AccountModel
from reflink.accounts.domain.errors import AccountAlreadyExists
from reflink.accounts.domain.model import Account
from reflink.accounts.domain.repository import AbstractAccountRepository


class DjangoAccountRepository(AbstractAccountRepository):
    def add(self, account: Account) -> None:
        model = AccountModel(
            id=account.id,
            email=account.email,
            is_operator=account.is_operator,
            is_active=account.is_active,
        )
        model.set_unusable_password()
        try:
            with transaction.atomic():
                model.save()
        except IntegrityError as exc:
            raise AccountAlreadyExists(account.email) from exc

    def get(self, account_id: UUID) -> Account | None:
        model = AccountModel.objects.filter(pk=account_id).first()
        if model is None:
            return None
        return to_domain(model)

    def get_by_email(self, email: str) -> Account | None:
        model = AccountModel.objects.filter(email=email).first()
        if model is None:
            return None
        return to_domain(model)

    def save(self, account: Account) -> None:
        AccountModel.objects.filter(pk=account.id).update(
            email=account.email,
            is_operator=account.is_operator,
            is_active=account.is_active,
        )

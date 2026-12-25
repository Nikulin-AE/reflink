from __future__ import annotations

from reflink.accounts.domain.errors import AccountAlreadyExists
from reflink.accounts.domain.model import Account, normalize_email
from reflink.accounts.service_layer.ports import AccountUnitOfWork


def get_or_register(uow: AccountUnitOfWork, email: str) -> Account:
    normalized = normalize_email(email)
    account = uow.accounts.get_by_email(normalized)
    if account is not None:
        account.ensure_can_login()
        return account
    account = Account.register(normalized)
    try:
        uow.accounts.add(account)
    except AccountAlreadyExists:
        existing = uow.accounts.get_by_email(normalized)
        if existing is None:
            raise
        existing.ensure_can_login()
        return existing
    return account

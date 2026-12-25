from __future__ import annotations

from reflink.accounts.adapters.models import AccountModel
from reflink.accounts.domain.model import Account


def to_domain(model: AccountModel) -> Account:
    return Account(
        id=model.id,
        email=model.email,
        is_operator=model.is_operator,
        is_active=model.is_active,
    )

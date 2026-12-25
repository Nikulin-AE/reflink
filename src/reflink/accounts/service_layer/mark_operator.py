from __future__ import annotations

from uuid import UUID

from reflink.accounts.domain.model import normalize_email
from reflink.accounts.service_layer.accounts import get_or_register
from reflink.accounts.service_layer.commands import MarkOperator as MarkOperatorCommand
from reflink.accounts.service_layer.ports import AccountUnitOfWork


class MarkOperator:
    def __init__(self, uow: AccountUnitOfWork) -> None:
        self.uow = uow

    def __call__(self, cmd: MarkOperatorCommand) -> UUID:
        email = normalize_email(cmd.email)
        with self.uow:
            account = get_or_register(self.uow, email)
            account.mark_operator()
            self.uow.accounts.save(account)
            self.uow.commit()
            return account.id

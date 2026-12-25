from __future__ import annotations

from uuid import UUID

from reflink.accounts.service_layer.accounts import get_or_register
from reflink.accounts.service_layer.commands import (
    LoginWithGoogle as LoginWithGoogleCommand,
)
from reflink.accounts.service_layer.ports import AccountUnitOfWork


class LoginWithGoogle:
    def __init__(self, uow: AccountUnitOfWork) -> None:
        self.uow = uow

    def __call__(self, cmd: LoginWithGoogleCommand) -> UUID:
        with self.uow:
            account = get_or_register(self.uow, cmd.email)
            self.uow.commit()
            return account.id

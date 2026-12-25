from __future__ import annotations

from typing import Any, Self

from django.db import transaction

from reflink.accounts.adapters.repository import DjangoAccountRepository
from reflink.accounts.domain.repository import AbstractAccountRepository
from reflink.service_layer.unit_of_work import AbstractUnitOfWork


class DjangoUnitOfWork(AbstractUnitOfWork):
    accounts: AbstractAccountRepository

    def __init__(self) -> None:
        self._committed = False
        self._atomic: Any = None

    def __enter__(self) -> Self:
        self._committed = False
        self._atomic = transaction.atomic()
        self._atomic.__enter__()
        self.accounts = DjangoAccountRepository()
        return self

    def __exit__(self, *args: object) -> None:
        try:
            if args[0] is not None or not self._committed:
                self.rollback()
        finally:
            if self._atomic is not None:
                self._atomic.__exit__(*args)
                self._atomic = None

    def _commit(self) -> None:
        self._committed = True

    def rollback(self) -> None:
        if self._atomic is not None and not self._committed:
            transaction.set_rollback(True)

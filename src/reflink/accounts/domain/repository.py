from __future__ import annotations

import abc
from uuid import UUID

from reflink.accounts.domain.model import Account


class AbstractAccountRepository(abc.ABC):
    @abc.abstractmethod
    def add(self, account: Account) -> None:
        raise NotImplementedError

    @abc.abstractmethod
    def get(self, account_id: UUID) -> Account | None:
        raise NotImplementedError

    @abc.abstractmethod
    def get_by_email(self, email: str) -> Account | None:
        raise NotImplementedError

    @abc.abstractmethod
    def save(self, account: Account) -> None:
        raise NotImplementedError

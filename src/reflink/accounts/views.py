from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol
from uuid import UUID


@dataclass(frozen=True)
class CabinetAccount:
    email: str
    is_operator: bool


class AccountQueries(Protocol):
    def get_cabinet_account(self, account_id: UUID) -> CabinetAccount | None: ...


def cabinet_account(
    queries: AccountQueries,
    account_id: UUID,
) -> CabinetAccount | None:
    return queries.get_cabinet_account(account_id)

from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID, uuid4

from reflink.accounts.domain.errors import AccountDisabled, InvalidEmail


def normalize_email(raw: str) -> str:
    email = raw.strip().casefold()
    if not email or email.count("@") != 1:
        raise InvalidEmail(raw)
    local, domain = email.split("@")
    if not local or not domain or "." not in domain or " " in email:
        raise InvalidEmail(raw)
    return email


@dataclass
class Account:
    id: UUID
    email: str
    is_operator: bool = False
    is_active: bool = True

    @classmethod
    def register(cls, email: str, account_id: UUID | None = None) -> Account:
        return cls(id=account_id or uuid4(), email=normalize_email(email))

    def ensure_can_login(self) -> None:
        if not self.is_active:
            raise AccountDisabled(self.email)

    def mark_operator(self) -> None:
        self.is_operator = True

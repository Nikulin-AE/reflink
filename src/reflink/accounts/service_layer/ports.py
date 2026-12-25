from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol, Self

from reflink.accounts.domain.repository import AbstractAccountRepository

OTP_TTL_SECONDS = 10 * 60
OTP_MAX_ATTEMPTS = 5
OTP_RESEND_SECONDS = 60
OTP_CODE_LENGTH = 6


@dataclass
class OtpChallenge:
    code_hash: str
    attempts: int
    sent_at: float


class OtpStore(Protocol):
    def get(self, email: str) -> OtpChallenge | None: ...

    def save(self, email: str, challenge: OtpChallenge, ttl_seconds: int) -> None: ...

    def delete(self, email: str) -> None: ...


class TaskQueue(Protocol):
    def enqueue_login_code_email(self, email: str, code: str) -> None: ...


class AccountUnitOfWork(Protocol):
    accounts: AbstractAccountRepository

    def __enter__(self) -> Self: ...

    def __exit__(self, *args: object) -> None: ...

    def commit(self) -> None: ...

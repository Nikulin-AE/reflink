from __future__ import annotations

from uuid import UUID

from reflink.accounts.domain.errors import AccountAlreadyExists
from reflink.accounts.domain.model import Account
from reflink.accounts.domain.repository import AbstractAccountRepository
from reflink.accounts.service_layer.ports import OtpChallenge
from reflink.service_layer.unit_of_work import AbstractUnitOfWork
from reflink.vacancies.views import SearchQuery, VacancyCard, VacancyQueries


class FakeUnitOfWork(AbstractUnitOfWork):
    accounts: AbstractAccountRepository

    def __init__(self) -> None:
        self.committed = False
        self.rolled_back = False
        self.accounts = FakeAccountRepository()

    def _commit(self) -> None:
        self.committed = True

    def rollback(self) -> None:
        if not self.committed:
            self.rolled_back = True


class FakeAccountRepository(AbstractAccountRepository):
    def __init__(self) -> None:
        self._items: dict[UUID, Account] = {}

    def add(self, account: Account) -> None:
        if self.get_by_email(account.email) is not None:
            raise AccountAlreadyExists(account.email)
        self._items[account.id] = account

    def get(self, account_id: UUID) -> Account | None:
        return self._items.get(account_id)

    def get_by_email(self, email: str) -> Account | None:
        for account in self._items.values():
            if account.email == email:
                return account
        return None

    def save(self, account: Account) -> None:
        self._items[account.id] = account


class FakeOtpStore:
    def __init__(self) -> None:
        self._items: dict[str, OtpChallenge] = {}

    def get(self, email: str) -> OtpChallenge | None:
        challenge = self._items.get(email)
        if challenge is None:
            return None
        return OtpChallenge(
            code_hash=challenge.code_hash,
            attempts=challenge.attempts,
            sent_at=challenge.sent_at,
        )

    def save(self, email: str, challenge: OtpChallenge, ttl_seconds: int) -> None:
        self._items[email] = OtpChallenge(
            code_hash=challenge.code_hash,
            attempts=challenge.attempts,
            sent_at=challenge.sent_at,
        )

    def delete(self, email: str) -> None:
        self._items.pop(email, None)


class FakeTaskQueue:
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def enqueue_login_code_email(self, email: str, code: str) -> None:
        self.sent.append((email, code))


class FakeClock:
    def __init__(self, now: float = 1_000_000.0) -> None:
        self.now = now

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


class FakeVacancyQueries(VacancyQueries):
    def __init__(self, cards: list[VacancyCard] | None = None) -> None:
        self.cards = cards or []
        self.last_query: SearchQuery | None = None

    def search(self, query: SearchQuery) -> list[VacancyCard]:
        self.last_query = query
        return list(self.cards)

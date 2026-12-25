from __future__ import annotations

import pytest

from reflink.accounts.domain.errors import (
    AccountDisabled,
    InvalidEmail,
    InvalidLoginCode,
    InvalidLoginCodeFormat,
    LoginCodeResendTooSoon,
    TooManyLoginAttempts,
)
from reflink.accounts.service_layer.commands import (
    LoginWithGoogle as LoginWithGoogleCommand,
)
from reflink.accounts.service_layer.commands import MarkOperator as MarkOperatorCommand
from reflink.accounts.service_layer.commands import (
    RequestLoginCode as RequestLoginCodeCommand,
)
from reflink.accounts.service_layer.commands import (
    VerifyLoginCode as VerifyLoginCodeCommand,
)
from reflink.accounts.service_layer.login_with_google import LoginWithGoogle
from reflink.accounts.service_layer.logout import Logout
from reflink.accounts.service_layer.mark_operator import MarkOperator
from reflink.accounts.service_layer.request_login_code import RequestLoginCode
from reflink.accounts.service_layer.verify_login_code import VerifyLoginCode
from tests.unit.fakes import FakeClock, FakeOtpStore, FakeTaskQueue, FakeUnitOfWork

PEPPER = "test-pepper"


def _request(
    store: FakeOtpStore,
    tasks: FakeTaskQueue,
    clock: FakeClock,
    code: str = "123456",
) -> RequestLoginCode:
    return RequestLoginCode(
        store,
        tasks,
        PEPPER,
        clock,
        code_factory=lambda: code,
    )


def _verify(
    uow: FakeUnitOfWork,
    store: FakeOtpStore,
    clock: FakeClock,
) -> VerifyLoginCode:
    return VerifyLoginCode(uow, store, PEPPER, clock)


def test_request_login_code_stores_hash_and_enqueues_email() -> None:
    store = FakeOtpStore()
    tasks = FakeTaskQueue()
    clock = FakeClock()

    _request(store, tasks, clock)(RequestLoginCodeCommand(email="User@Example.COM"))

    challenge = store.get("user@example.com")
    assert challenge is not None
    assert challenge.code_hash != "123456"
    assert challenge.attempts == 0
    assert tasks.sent == [("user@example.com", "123456")]


def test_request_login_code_rejects_invalid_email() -> None:
    with pytest.raises(InvalidEmail):
        _request(FakeOtpStore(), FakeTaskQueue(), FakeClock())(
            RequestLoginCodeCommand(email="not-an-email")
        )


def test_request_login_code_rejects_resend_within_cooldown() -> None:
    store = FakeOtpStore()
    tasks = FakeTaskQueue()
    clock = FakeClock()
    request = _request(store, tasks, clock)
    request(RequestLoginCodeCommand(email="user@example.com"))

    with pytest.raises(LoginCodeResendTooSoon):
        request(RequestLoginCodeCommand(email="user@example.com"))


def test_request_login_code_allows_resend_after_cooldown() -> None:
    store = FakeOtpStore()
    tasks = FakeTaskQueue()
    clock = FakeClock()
    request = _request(store, tasks, clock, code="123456")
    request(RequestLoginCodeCommand(email="user@example.com"))
    clock.advance(60)
    request = _request(store, tasks, clock, code="654321")

    request(RequestLoginCodeCommand(email="user@example.com"))

    assert tasks.sent[-1] == ("user@example.com", "654321")


def test_verify_login_code_creates_account() -> None:
    uow = FakeUnitOfWork()
    store = FakeOtpStore()
    tasks = FakeTaskQueue()
    clock = FakeClock()
    _request(store, tasks, clock)(RequestLoginCodeCommand(email="user@example.com"))

    account_id = _verify(uow, store, clock)(
        VerifyLoginCodeCommand(email="user@example.com", code="123456")
    )

    account = uow.accounts.get(account_id)
    assert account is not None
    assert account.email == "user@example.com"
    assert store.get("user@example.com") is None
    assert uow.committed is True


def test_verify_login_code_reuses_account_for_same_email() -> None:
    uow = FakeUnitOfWork()
    store = FakeOtpStore()
    tasks = FakeTaskQueue()
    clock = FakeClock()
    request = _request(store, tasks, clock)
    verify = _verify(uow, store, clock)
    request(RequestLoginCodeCommand(email="user@example.com"))
    first_id = verify(VerifyLoginCodeCommand(email="user@example.com", code="123456"))
    clock.advance(60)
    request(RequestLoginCodeCommand(email="User@Example.com"))

    second_id = verify(VerifyLoginCodeCommand(email="User@Example.com", code="123456"))

    assert first_id == second_id


def test_verify_login_code_rejects_wrong_code() -> None:
    uow = FakeUnitOfWork()
    store = FakeOtpStore()
    clock = FakeClock()
    _request(store, FakeTaskQueue(), clock)(
        RequestLoginCodeCommand(email="user@example.com")
    )

    with pytest.raises(InvalidLoginCode):
        _verify(uow, store, clock)(
            VerifyLoginCodeCommand(email="user@example.com", code="000000")
        )


def test_verify_login_code_rejects_malformed_code() -> None:
    with pytest.raises(InvalidLoginCodeFormat):
        _verify(FakeUnitOfWork(), FakeOtpStore(), FakeClock())(
            VerifyLoginCodeCommand(email="user@example.com", code="12ab")
        )


def test_verify_login_code_locks_after_five_failures() -> None:
    uow = FakeUnitOfWork()
    store = FakeOtpStore()
    clock = FakeClock()
    _request(store, FakeTaskQueue(), clock)(
        RequestLoginCodeCommand(email="user@example.com")
    )
    verify = _verify(uow, store, clock)
    for _ in range(4):
        with pytest.raises(InvalidLoginCode):
            verify(VerifyLoginCodeCommand(email="user@example.com", code="000000"))

    with pytest.raises(TooManyLoginAttempts):
        verify(VerifyLoginCodeCommand(email="user@example.com", code="000000"))

    with pytest.raises(InvalidLoginCode):
        verify(VerifyLoginCodeCommand(email="user@example.com", code="123456"))


def test_google_and_otp_open_the_same_account() -> None:
    uow = FakeUnitOfWork()
    store = FakeOtpStore()
    clock = FakeClock()
    _request(store, FakeTaskQueue(), clock)(
        RequestLoginCodeCommand(email="user@example.com")
    )
    otp_id = _verify(uow, store, clock)(
        VerifyLoginCodeCommand(email="user@example.com", code="123456")
    )

    google_id = LoginWithGoogle(uow)(LoginWithGoogleCommand(email="User@Example.com"))

    assert otp_id == google_id


def test_login_with_google_creates_account() -> None:
    uow = FakeUnitOfWork()

    account_id = LoginWithGoogle(uow)(
        LoginWithGoogleCommand(email="google@example.com")
    )

    account = uow.accounts.get(account_id)
    assert account is not None
    assert account.email == "google@example.com"


def test_disabled_account_cannot_login() -> None:
    uow = FakeUnitOfWork()
    store = FakeOtpStore()
    clock = FakeClock()
    _request(store, FakeTaskQueue(), clock)(
        RequestLoginCodeCommand(email="user@example.com")
    )
    account_id = _verify(uow, store, clock)(
        VerifyLoginCodeCommand(email="user@example.com", code="123456")
    )
    account = uow.accounts.get(account_id)
    assert account is not None
    account.is_active = False
    uow.accounts.save(account)

    with pytest.raises(AccountDisabled):
        LoginWithGoogle(uow)(LoginWithGoogleCommand(email="user@example.com"))


def test_mark_operator_sets_flag() -> None:
    uow = FakeUnitOfWork()

    account_id = MarkOperator(uow)(MarkOperatorCommand(email="ops@example.com"))

    account = uow.accounts.get(account_id)
    assert account is not None
    assert account.is_operator is True


def test_logout_is_a_noop_use_case() -> None:
    Logout()()

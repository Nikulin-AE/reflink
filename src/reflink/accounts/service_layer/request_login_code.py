from __future__ import annotations

from collections.abc import Callable

from reflink.accounts.domain.errors import LoginCodeResendTooSoon
from reflink.accounts.domain.model import normalize_email
from reflink.accounts.service_layer.commands import (
    RequestLoginCode as RequestLoginCodeCommand,
)
from reflink.accounts.service_layer.otp import generate_login_code, hash_login_code
from reflink.accounts.service_layer.ports import (
    OTP_RESEND_SECONDS,
    OTP_TTL_SECONDS,
    OtpChallenge,
    OtpStore,
    TaskQueue,
)


class RequestLoginCode:
    def __init__(
        self,
        otp_store: OtpStore,
        tasks: TaskQueue,
        pepper: str,
        clock: Callable[[], float],
        code_factory: Callable[[], str] = generate_login_code,
    ) -> None:
        self.otp_store = otp_store
        self.tasks = tasks
        self.pepper = pepper
        self.clock = clock
        self.code_factory = code_factory

    def __call__(self, cmd: RequestLoginCodeCommand) -> None:
        email = normalize_email(cmd.email)
        now = self.clock()
        current = self.otp_store.get(email)
        if current is not None and now - current.sent_at < OTP_RESEND_SECONDS:
            raise LoginCodeResendTooSoon(email)
        code = self.code_factory()
        challenge = OtpChallenge(
            code_hash=hash_login_code(email, code, self.pepper),
            attempts=0,
            sent_at=now,
        )
        self.otp_store.save(email, challenge, OTP_TTL_SECONDS)
        self.tasks.enqueue_login_code_email(email, code)

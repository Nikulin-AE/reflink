from __future__ import annotations

from collections.abc import Callable
from uuid import UUID

from reflink.accounts.domain.errors import InvalidLoginCode, TooManyLoginAttempts
from reflink.accounts.domain.model import normalize_email
from reflink.accounts.service_layer.accounts import get_or_register
from reflink.accounts.service_layer.commands import (
    VerifyLoginCode as VerifyLoginCodeCommand,
)
from reflink.accounts.service_layer.otp import login_codes_match, normalize_login_code
from reflink.accounts.service_layer.ports import (
    OTP_MAX_ATTEMPTS,
    OTP_TTL_SECONDS,
    AccountUnitOfWork,
    OtpStore,
)


class VerifyLoginCode:
    def __init__(
        self,
        uow: AccountUnitOfWork,
        otp_store: OtpStore,
        pepper: str,
        clock: Callable[[], float],
    ) -> None:
        self.uow = uow
        self.otp_store = otp_store
        self.pepper = pepper
        self.clock = clock

    def __call__(self, cmd: VerifyLoginCodeCommand) -> UUID:
        email = normalize_email(cmd.email)
        code = normalize_login_code(cmd.code)
        challenge = self.otp_store.get(email)
        if challenge is None:
            raise InvalidLoginCode(email)
        if challenge.attempts >= OTP_MAX_ATTEMPTS:
            self.otp_store.delete(email)
            raise TooManyLoginAttempts(email)
        if not login_codes_match(email, code, self.pepper, challenge.code_hash):
            challenge.attempts += 1
            remaining = max(
                1, int(OTP_TTL_SECONDS - (self.clock() - challenge.sent_at))
            )
            if challenge.attempts >= OTP_MAX_ATTEMPTS:
                self.otp_store.delete(email)
                raise TooManyLoginAttempts(email)
            self.otp_store.save(email, challenge, remaining)
            raise InvalidLoginCode(email)
        self.otp_store.delete(email)
        with self.uow:
            account = get_or_register(self.uow, email)
            self.uow.commit()
            return account.id

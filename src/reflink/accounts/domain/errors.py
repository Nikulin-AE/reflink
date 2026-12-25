from reflink.shared.errors import DomainError


class InvalidEmail(DomainError):
    """Email is empty or malformed."""


class AccountAlreadyExists(DomainError):
    """An account with this email already exists."""


class AccountDisabled(DomainError):
    """The account cannot sign in."""


class InvalidLoginCode(DomainError):
    """The login code is missing, expired, or does not match."""


class TooManyLoginAttempts(DomainError):
    """The login code was rejected too many times."""


class LoginCodeResendTooSoon(DomainError):
    """A new login code was requested before the cooldown elapsed."""


class InvalidLoginCodeFormat(DomainError):
    """The submitted login code is not six digits."""

from __future__ import annotations

import hashlib
import hmac
import secrets

from reflink.accounts.domain.errors import InvalidLoginCodeFormat
from reflink.accounts.service_layer.ports import OTP_CODE_LENGTH


def generate_login_code() -> str:
    return f"{secrets.randbelow(10**OTP_CODE_LENGTH):0{OTP_CODE_LENGTH}d}"


def hash_login_code(email: str, code: str, pepper: str) -> str:
    payload = f"{pepper}:{email}:{code}".encode()
    return hashlib.sha256(payload).hexdigest()


def login_codes_match(email: str, code: str, pepper: str, code_hash: str) -> bool:
    candidate = hash_login_code(email, code, pepper)
    return hmac.compare_digest(candidate, code_hash)


def normalize_login_code(raw: str) -> str:
    code = raw.strip()
    if len(code) != OTP_CODE_LENGTH or not code.isdigit():
        raise InvalidLoginCodeFormat(raw)
    return code

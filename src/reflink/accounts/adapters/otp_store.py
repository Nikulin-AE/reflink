from __future__ import annotations

import json

import redis
from django.conf import settings

from reflink.accounts.service_layer.ports import OtpChallenge


class RedisOtpStore:
    def __init__(self, client: redis.Redis | None = None) -> None:
        self._client = client or redis.Redis.from_url(
            settings.REDIS_URL,
            decode_responses=True,
        )

    def get(self, email: str) -> OtpChallenge | None:
        raw = self._client.get(self._key(email))
        if raw is None:
            return None
        payload = json.loads(raw)
        return OtpChallenge(
            code_hash=str(payload["code_hash"]),
            attempts=int(payload["attempts"]),
            sent_at=float(payload["sent_at"]),
        )

    def save(self, email: str, challenge: OtpChallenge, ttl_seconds: int) -> None:
        payload = json.dumps(
            {
                "code_hash": challenge.code_hash,
                "attempts": challenge.attempts,
                "sent_at": challenge.sent_at,
            }
        )
        self._client.set(self._key(email), payload, ex=ttl_seconds)

    def delete(self, email: str) -> None:
        self._client.delete(self._key(email))

    def _key(self, email: str) -> str:
        return f"otp:{email}"

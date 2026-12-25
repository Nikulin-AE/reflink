from __future__ import annotations

from typing import Any, cast

from django.db import transaction

from reflink.accounts.entrypoints.tasks import send_login_code_email


class CeleryTaskQueue:
    def enqueue_login_code_email(self, email: str, code: str) -> None:
        task = cast(Any, send_login_code_email)
        transaction.on_commit(lambda: task.delay(email, code))

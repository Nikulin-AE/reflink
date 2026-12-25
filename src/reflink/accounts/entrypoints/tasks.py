from __future__ import annotations

from celery import shared_task
from reflink.accounts.adapters.email import DjangoEmailSender


@shared_task  # type: ignore[untyped-decorator]
def send_login_code_email(email: str, code: str) -> None:
    DjangoEmailSender().send_login_code(email, code)

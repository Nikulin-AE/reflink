from __future__ import annotations

from uuid import UUID

from django.contrib.auth import login as django_login
from django.http import HttpRequest

from reflink.accounts.adapters.models import AccountModel


def login_account(request: HttpRequest, account_id: UUID) -> None:
    user = AccountModel.objects.get(pk=account_id)
    django_login(request, user, backend="django.contrib.auth.backends.ModelBackend")

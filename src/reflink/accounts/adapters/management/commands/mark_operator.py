from __future__ import annotations

from typing import Any

from django.core.management.base import BaseCommand, CommandError, CommandParser

from reflink.accounts.domain.errors import InvalidEmail
from reflink.accounts.service_layer.commands import MarkOperator as MarkOperatorCommand
from reflink.bootstrap import mark_operator


class Command(BaseCommand):
    help = "Mark an account as operator, creating it if needed."

    def add_arguments(self, parser: CommandParser) -> None:
        parser.add_argument("email")

    def handle(self, *args: Any, **options: Any) -> None:
        email = str(options["email"])
        try:
            account_id = mark_operator()(MarkOperatorCommand(email=email))
        except InvalidEmail as exc:
            raise CommandError("Invalid email") from exc
        self.stdout.write(self.style.SUCCESS(f"Operator account {account_id}"))

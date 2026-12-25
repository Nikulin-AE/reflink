from __future__ import annotations

from typing import Any

from django.core.management.base import BaseCommand

from reflink.vacancies.adapters.seed import seed_vacancies


class Command(BaseCommand):
    help = "Fill search with pilot employee and aggregated vacancies."

    def handle(self, *args: Any, **options: Any) -> None:
        employee_created, aggregated_created = seed_vacancies()
        self.stdout.write(
            self.style.SUCCESS(
                "Seeded vacancies: "
                f"{employee_created} employee, {aggregated_created} aggregated"
            )
        )

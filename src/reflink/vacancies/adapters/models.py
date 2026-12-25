from __future__ import annotations

import uuid

from django.db import models


class EmployeeVacancyModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    referrer_username = models.CharField(max_length=32)
    company = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    company_key = models.CharField(max_length=200)
    title_key = models.CharField(max_length=200)
    description = models.TextField()
    specialization = models.CharField(max_length=64)
    skills = models.JSONField(default=list)
    work_formats = models.JSONField(default=list)
    published_at = models.DateTimeField()
    withdrawn = models.BooleanField(default=False)
    hidden = models.BooleanField(default=False)

    class Meta:
        db_table = "vacancies_employee_vacancy"
        constraints = [
            models.UniqueConstraint(
                fields=["referrer_username", "company_key", "title_key"],
                name="vacancies_employee_unique_publication",
            ),
        ]
        indexes = [
            models.Index(fields=["published_at"]),
        ]

    def __str__(self) -> str:
        return f"{self.company}: {self.title}"


class AggregatedVacancyModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    source = models.CharField(max_length=200)
    source_url = models.URLField()
    company = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    company_key = models.CharField(max_length=200)
    title_key = models.CharField(max_length=200)
    description = models.TextField()
    specialization = models.CharField(max_length=64)
    skills = models.JSONField(default=list)
    work_formats = models.JSONField(default=list)
    source_reward = models.CharField(max_length=300)
    checked_on = models.DateTimeField()
    transfer_method = models.TextField()
    program_requirements = models.TextField()
    published_at = models.DateTimeField()
    hidden = models.BooleanField(default=False)

    class Meta:
        db_table = "vacancies_aggregated_vacancy"
        constraints = [
            models.UniqueConstraint(
                fields=["company_key", "title_key"],
                name="vacancies_aggregated_unique_card",
            ),
        ]
        indexes = [
            models.Index(fields=["published_at"]),
        ]

    def __str__(self) -> str:
        return f"{self.company}: {self.title}"

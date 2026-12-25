from __future__ import annotations

import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("reflink")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks(
    [
        "reflink.accounts.entrypoints",
        "reflink.referrers.entrypoints",
        "reflink.vacancies.entrypoints",
        "reflink.applications.entrypoints",
    ]
)

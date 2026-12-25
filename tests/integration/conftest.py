from __future__ import annotations

import os

import pytest

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")


@pytest.fixture(autouse=True)
def _celery_eager() -> None:
    from config.celery import app

    app.conf.task_always_eager = True
    app.conf.task_eager_propagates = True

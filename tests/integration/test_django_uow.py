import pytest
from django.db import connection

from reflink.adapters.unit_of_work import DjangoUnitOfWork


@pytest.mark.django_db(transaction=True)
def test_django_uow_commit_keeps_connection_usable() -> None:
    with DjangoUnitOfWork() as uow:
        uow.commit()
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        assert cursor.fetchone() == (1,)


@pytest.mark.django_db(transaction=True)
def test_django_uow_rollback_without_commit() -> None:
    with DjangoUnitOfWork():
        pass
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")
        assert cursor.fetchone() == (1,)

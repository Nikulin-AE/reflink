from tests.unit.fakes import FakeUnitOfWork


def test_uow_commit_marks_success() -> None:
    uow = FakeUnitOfWork()
    with uow:
        uow.commit()
    assert uow.committed is True
    assert uow.rolled_back is False


def test_uow_rolls_back_without_commit() -> None:
    uow = FakeUnitOfWork()
    with uow:
        pass
    assert uow.committed is False
    assert uow.rolled_back is True

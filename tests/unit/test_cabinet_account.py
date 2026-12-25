from uuid import uuid4

from reflink.accounts.views import CabinetAccount, cabinet_account


class FakeAccountQueries:
    def __init__(self, account: CabinetAccount | None) -> None:
        self.account = account

    def get_cabinet_account(self, account_id: object) -> CabinetAccount | None:
        return self.account


def test_cabinet_account_returns_query_result() -> None:
    account = CabinetAccount(email="user@example.com", is_operator=False)
    result = cabinet_account(FakeAccountQueries(account), uuid4())
    assert result == account

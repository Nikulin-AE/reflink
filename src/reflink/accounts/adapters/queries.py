from __future__ import annotations

from uuid import UUID

from reflink.accounts.adapters.models import AccountModel
from reflink.accounts.views import AccountQueries, CabinetAccount


class DjangoAccountQueries(AccountQueries):
    def get_cabinet_account(self, account_id: UUID) -> CabinetAccount | None:
        model = AccountModel.objects.filter(pk=account_id).first()
        if model is None:
            return None
        return CabinetAccount(email=model.email, is_operator=model.is_operator)

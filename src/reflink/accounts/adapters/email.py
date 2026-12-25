from __future__ import annotations

from django.core.mail import send_mail


class DjangoEmailSender:
    def send_login_code(self, email: str, code: str) -> None:
        send_mail(
            "Код входа в reflink",
            (
                f"Код входа: {code}\n"
                "Код действует 10 минут. "
                "Если вы не запрашивали вход, проигнорируйте это письмо."
            ),
            None,
            [email],
        )

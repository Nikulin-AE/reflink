from __future__ import annotations

from urllib.parse import urlparse
from uuid import UUID

from django.contrib.auth import logout as django_logout
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods, require_POST

from reflink.accounts.adapters.google import (
    GoogleLoginFailed,
    GoogleNotConfigured,
    finish_google_login,
    start_google_login,
)
from reflink.accounts.adapters.session import login_account
from reflink.accounts.domain.errors import (
    AccountDisabled,
    InvalidEmail,
    InvalidLoginCode,
    InvalidLoginCodeFormat,
    LoginCodeResendTooSoon,
    TooManyLoginAttempts,
)
from reflink.accounts.entrypoints.forms import RequestLoginCodeForm, VerifyLoginCodeForm
from reflink.accounts.service_layer.commands import (
    LoginWithGoogle as LoginWithGoogleCommand,
)
from reflink.accounts.service_layer.commands import (
    RequestLoginCode as RequestLoginCodeCommand,
)
from reflink.accounts.service_layer.commands import (
    VerifyLoginCode as VerifyLoginCodeCommand,
)
from reflink.accounts.service_layer.logout import Logout
from reflink.accounts.views import cabinet_account
from reflink.bootstrap import (
    account_queries,
    login_with_google,
    request_login_code,
    verify_login_code,
)

SESSION_EMAIL_KEY = "login_email"
SESSION_NEXT_KEY = "login_next"


def _safe_next(raw: str | None) -> str:
    if not raw:
        return reverse("cabinet")
    parsed = urlparse(raw)
    if (
        parsed.scheme
        or parsed.netloc
        or not raw.startswith("/")
        or raw.startswith("//")
    ):
        return reverse("cabinet")
    return raw


def _account_id(request: HttpRequest) -> UUID:
    return UUID(str(request.user.pk))


@require_http_methods(["GET", "POST"])
def login_view(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect(_safe_next(request.GET.get("next")))
    form = RequestLoginCodeForm(
        request.POST or None,
        initial={"next": request.GET.get("next", "")},
    )
    error = ""
    if request.method == "POST" and form.is_valid():
        email = str(form.cleaned_data["email"])
        next_url = _safe_next(
            str(form.cleaned_data.get("next") or request.GET.get("next"))
        )
        try:
            request_login_code()(RequestLoginCodeCommand(email=email))
        except InvalidEmail:
            error = "Укажите корректный email."
        except LoginCodeResendTooSoon:
            error = "Новый код можно запросить через минуту."
        else:
            request.session[SESSION_EMAIL_KEY] = email.strip().casefold()
            request.session[SESSION_NEXT_KEY] = next_url
            return redirect("login_code")
    return render(
        request,
        "accounts/login.html",
        {
            "form": form,
            "error": error,
            "next": request.GET.get("next", ""),
        },
    )


@require_http_methods(["GET", "POST"])
def login_code_view(request: HttpRequest) -> HttpResponse:
    email = request.session.get(SESSION_EMAIL_KEY)
    if not email:
        return redirect("login")
    form = VerifyLoginCodeForm(request.POST or None)
    error = ""
    if request.method == "POST" and form.is_valid():
        try:
            account_id = verify_login_code()(
                VerifyLoginCodeCommand(
                    email=str(email),
                    code=str(form.cleaned_data["code"]),
                )
            )
        except InvalidLoginCode, InvalidLoginCodeFormat:
            error = "Неверный или просроченный код."
        except TooManyLoginAttempts:
            error = "Слишком много попыток. Запросите новый код."
        except AccountDisabled:
            error = "Этот аккаунт отключён."
        else:
            next_url = _safe_next(str(request.session.get(SESSION_NEXT_KEY) or ""))
            request.session.pop(SESSION_EMAIL_KEY, None)
            request.session.pop(SESSION_NEXT_KEY, None)
            login_account(request, account_id)
            return redirect(next_url)
    return render(
        request,
        "accounts/login_code.html",
        {"form": form, "error": error, "email": email},
    )


@require_http_methods(["GET"])
def google_start_view(request: HttpRequest) -> HttpResponse:
    request.session[SESSION_NEXT_KEY] = _safe_next(request.GET.get("next"))
    redirect_uri = request.build_absolute_uri(reverse("google_callback"))
    try:
        return start_google_login(request, redirect_uri)
    except GoogleNotConfigured:
        return render(
            request,
            "accounts/login.html",
            {
                "form": RequestLoginCodeForm(),
                "error": "Вход через Google сейчас недоступен.",
                "next": request.GET.get("next", ""),
            },
            status=503,
        )


@require_http_methods(["GET"])
def google_callback_view(request: HttpRequest) -> HttpResponse:
    try:
        email = finish_google_login(request)
        account_id = login_with_google()(LoginWithGoogleCommand(email=email))
    except GoogleLoginFailed, GoogleNotConfigured, InvalidEmail, AccountDisabled:
        return render(
            request,
            "accounts/login.html",
            {
                "form": RequestLoginCodeForm(),
                "error": "Не удалось войти через Google.",
                "next": "",
            },
            status=400,
        )
    next_url = _safe_next(str(request.session.pop(SESSION_NEXT_KEY, "") or ""))
    login_account(request, account_id)
    return redirect(next_url)


@require_POST
def logout_view(request: HttpRequest) -> HttpResponse:
    Logout()()
    django_logout(request)
    return redirect("search")


@login_required
@require_http_methods(["GET"])
def cabinet_view(request: HttpRequest) -> HttpResponse:
    account = cabinet_account(account_queries(), _account_id(request))
    if account is None:
        return redirect("login")
    return render(
        request,
        "accounts/cabinet.html",
        {"email": account.email, "is_operator": account.is_operator},
    )

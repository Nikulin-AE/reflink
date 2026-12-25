from __future__ import annotations

from typing import Any, cast

from authlib.integrations.django_client import OAuth
from django.conf import settings
from django.http import HttpRequest, HttpResponse


class GoogleLoginFailed(Exception):
    """Google did not return a verified email."""


class GoogleNotConfigured(Exception):
    """Google OAuth credentials are missing."""


_oauth = OAuth()
_oauth.register(
    name="google",
    server_metadata_url="https://accounts.google.com/.well-known/openid-configuration",
    client_kwargs={"scope": "openid email profile", "code_challenge_method": "S256"},
)


def google_is_configured() -> bool:
    return bool(settings.GOOGLE_CLIENT_ID and settings.GOOGLE_CLIENT_SECRET)


def start_google_login(request: HttpRequest, redirect_uri: str) -> HttpResponse:
    _ensure_configured()
    client = _google_client()
    return cast(HttpResponse, client.authorize_redirect(request, redirect_uri))


def finish_google_login(request: HttpRequest) -> str:
    _ensure_configured()
    client = _google_client()
    token: dict[str, Any] = client.authorize_access_token(request)
    userinfo = token.get("userinfo") or {}
    email = str(userinfo.get("email") or "").strip()
    verified = userinfo.get("email_verified")
    if not email or verified is False:
        raise GoogleLoginFailed
    return email


def _ensure_configured() -> None:
    if not google_is_configured():
        raise GoogleNotConfigured


def _google_client() -> Any:
    client = _oauth.google
    client.client_id = settings.GOOGLE_CLIENT_ID
    client.client_secret = settings.GOOGLE_CLIENT_SECRET
    return client

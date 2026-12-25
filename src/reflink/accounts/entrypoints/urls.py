from django.urls import path

from reflink.accounts.entrypoints.views import (
    cabinet_view,
    google_callback_view,
    google_start_view,
    login_code_view,
    login_view,
    logout_view,
)

urlpatterns = [
    path("login/", login_view, name="login"),
    path("login/code/", login_code_view, name="login_code"),
    path("login/google/", google_start_view, name="google_login"),
    path("login/google/callback/", google_callback_view, name="google_callback"),
    path("logout/", logout_view, name="logout"),
    path("cabinet/", cabinet_view, name="cabinet"),
]

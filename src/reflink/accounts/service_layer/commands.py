from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RequestLoginCode:
    email: str


@dataclass(frozen=True)
class VerifyLoginCode:
    email: str
    code: str


@dataclass(frozen=True)
class LoginWithGoogle:
    email: str


@dataclass(frozen=True)
class MarkOperator:
    email: str

from __future__ import annotations

import time

from django.conf import settings

from reflink.accounts.adapters.otp_store import RedisOtpStore
from reflink.accounts.adapters.queries import DjangoAccountQueries
from reflink.accounts.adapters.task_queue import CeleryTaskQueue
from reflink.accounts.service_layer.login_with_google import LoginWithGoogle
from reflink.accounts.service_layer.mark_operator import MarkOperator
from reflink.accounts.service_layer.ports import OtpStore, TaskQueue
from reflink.accounts.service_layer.request_login_code import RequestLoginCode
from reflink.accounts.service_layer.verify_login_code import VerifyLoginCode
from reflink.accounts.views import AccountQueries
from reflink.adapters.unit_of_work import DjangoUnitOfWork
from reflink.service_layer.unit_of_work import AbstractUnitOfWork
from reflink.vacancies.adapters.queries import DjangoVacancyQueries
from reflink.vacancies.views import VacancyQueries


def unit_of_work() -> AbstractUnitOfWork:
    return DjangoUnitOfWork()


def vacancy_queries() -> VacancyQueries:
    return DjangoVacancyQueries()


def account_queries() -> AccountQueries:
    return DjangoAccountQueries()


def otp_store() -> OtpStore:
    return RedisOtpStore()


def task_queue() -> TaskQueue:
    return CeleryTaskQueue()


def request_login_code() -> RequestLoginCode:
    return RequestLoginCode(
        otp_store(),
        task_queue(),
        pepper=settings.SECRET_KEY,
        clock=time.time,
    )


def verify_login_code() -> VerifyLoginCode:
    return VerifyLoginCode(
        DjangoUnitOfWork(),
        otp_store(),
        pepper=settings.SECRET_KEY,
        clock=time.time,
    )


def login_with_google() -> LoginWithGoogle:
    return LoginWithGoogle(DjangoUnitOfWork())


def mark_operator() -> MarkOperator:
    return MarkOperator(DjangoUnitOfWork())

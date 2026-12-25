from __future__ import annotations

from collections import defaultdict
from datetime import datetime
from typing import Any

from django.db.models import Q, QuerySet

from reflink.vacancies.adapters.models import (
    AggregatedVacancyModel,
    EmployeeVacancyModel,
)
from reflink.vacancies.views import (
    SearchQuery,
    VacancyCard,
    VacancyQueries,
    card_from_fields,
)


def _text_filter(qs: QuerySet[Any], query: SearchQuery) -> QuerySet[Any]:
    if query.company:
        qs = qs.filter(company__icontains=query.company)
    return qs


def _skill_filter(qs: QuerySet[Any], query: SearchQuery) -> QuerySet[Any]:
    if not query.skills:
        return qs
    if query.skill_match == "and":
        for skill in query.skills:
            qs = qs.filter(skills__contains=[skill])
        return qs
    matched = Q()
    for skill in query.skills:
        matched |= Q(skills__contains=[skill])
    return qs.filter(matched)


def _as_slugs(raw: object) -> tuple[str, ...]:
    if not isinstance(raw, list):
        return ()
    return tuple(str(item) for item in raw)


def _card_matches(card: VacancyCard, query: SearchQuery) -> bool:
    if query.specializations and card.specialization not in query.specializations:
        return False
    if not query.skills:
        return True
    card_skills = set(card.skills)
    selected = set(query.skills)
    if query.skill_match == "and":
        return selected.issubset(card_skills)
    return not card_skills.isdisjoint(selected)


class DjangoVacancyQueries(VacancyQueries):
    def search(self, query: SearchQuery) -> list[VacancyCard]:
        cards = [
            *self._aggregated_cards(query),
            *self._employee_cards(query),
        ]
        cards.sort(
            key=lambda card: card.published_at or datetime.min,
            reverse=True,
        )
        return cards

    def _aggregated_cards(self, query: SearchQuery) -> list[VacancyCard]:
        qs = AggregatedVacancyModel.objects.filter(hidden=False)
        qs = _text_filter(qs, query)
        if query.specializations:
            qs = qs.filter(specialization__in=query.specializations)
        qs = _skill_filter(qs, query)
        return [
            card_from_fields(
                company=row.company,
                title=row.title,
                card_type="aggregated",
                specialization=row.specialization,
                skills=_as_slugs(row.skills),
                work_formats=_as_slugs(row.work_formats),
                usernames=("reflink",),
                published_at=row.published_at,
                card_id=str(row.id),
                description=row.description,
                source_reward=row.source_reward,
                program_requirements=row.program_requirements,
            )
            for row in qs
        ]

    def _employee_cards(self, query: SearchQuery) -> list[VacancyCard]:
        qs = EmployeeVacancyModel.objects.filter(withdrawn=False, hidden=False)
        qs = _text_filter(qs, query).order_by("published_at")
        groups: dict[tuple[str, str], list[EmployeeVacancyModel]] = defaultdict(list)
        for row in qs:
            groups[(row.company_key, row.title_key)].append(row)

        cards: list[VacancyCard] = []
        for rows in groups.values():
            first = rows[0]
            newest = max(row.published_at for row in rows)
            usernames = tuple(dict.fromkeys(row.referrer_username for row in rows))
            card = card_from_fields(
                company=first.company,
                title=first.title,
                card_type="employee",
                specialization=first.specialization,
                skills=_as_slugs(first.skills),
                work_formats=_as_slugs(first.work_formats),
                usernames=usernames,
                published_at=newest,
                card_id=f"{first.company_key}:{first.title_key}",
                description=first.description,
            )
            if _card_matches(card, query):
                cards.append(card)
        return cards

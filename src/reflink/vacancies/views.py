from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from typing import Protocol

from reflink.vacancies.domain.catalog import (
    SKILLS,
    SPECIALIZATION_GROUPS,
    CatalogItem,
    SpecializationGroup,
    known_skills,
    known_specializations,
    skill_label,
    specialization_label,
    work_format_label,
)


@dataclass(frozen=True)
class SearchQuery:
    company: str = ""
    specializations: tuple[str, ...] = ()
    skills: tuple[str, ...] = ()
    skill_match: str = "or"


@dataclass(frozen=True)
class VacancyCard:
    company: str
    title: str
    card_type: str
    specialization: str = ""
    specialization_label: str = ""
    skills: tuple[str, ...] = ()
    skill_labels: tuple[str, ...] = ()
    work_formats: tuple[str, ...] = ()
    work_format_labels: tuple[str, ...] = ()
    usernames: tuple[str, ...] = ()
    published_at: datetime | None = None
    card_id: str = ""
    description: str = ""
    source_reward: str = ""
    program_requirements: str = ""


@dataclass(frozen=True)
class SearchFilters:
    specialization_groups: tuple[SpecializationGroup, ...] = field(
        default_factory=lambda: SPECIALIZATION_GROUPS
    )
    skills: tuple[CatalogItem, ...] = field(default_factory=lambda: SKILLS)


class VacancyQueries(Protocol):
    def search(self, query: SearchQuery) -> list[VacancyCard]: ...


def build_search_query(
    *,
    company: str = "",
    specializations: tuple[str, ...] | list[str] = (),
    skills: tuple[str, ...] | list[str] = (),
    skill_match: str = "or",
) -> SearchQuery:
    match = skill_match if skill_match in {"or", "and"} else "or"
    return SearchQuery(
        company=company.strip(),
        specializations=known_specializations(specializations),
        skills=known_skills(skills),
        skill_match=match,
    )


def card_from_fields(
    *,
    company: str,
    title: str,
    card_type: str,
    specialization: str,
    skills: tuple[str, ...] | list[str],
    work_formats: tuple[str, ...] | list[str] = (),
    usernames: tuple[str, ...] = (),
    published_at: datetime | None = None,
    card_id: str = "",
    description: str = "",
    source_reward: str = "",
    program_requirements: str = "",
) -> VacancyCard:
    skill_slugs = tuple(skills)
    format_slugs = tuple(work_formats)
    return VacancyCard(
        company=company,
        title=title,
        card_type=card_type,
        specialization=specialization,
        specialization_label=specialization_label(specialization),
        skills=skill_slugs,
        skill_labels=tuple(skill_label(slug) for slug in skill_slugs),
        work_formats=format_slugs,
        work_format_labels=tuple(work_format_label(slug) for slug in format_slugs),
        usernames=usernames,
        published_at=published_at,
        card_id=card_id,
        description=description,
        source_reward=source_reward,
        program_requirements=program_requirements,
    )


def search_filters() -> SearchFilters:
    return SearchFilters()


def search_vacancies(queries: VacancyQueries, query: SearchQuery) -> list[VacancyCard]:
    return queries.search(query)

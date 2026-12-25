from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from uuid import UUID, uuid4

from reflink.vacancies.domain.catalog import (
    known_skills,
    known_specializations,
    known_work_formats,
)
from reflink.vacancies.domain.errors import InvalidVacancy


def collapse_key(company: str, title: str) -> tuple[str, str]:
    return company.strip().casefold(), title.strip().casefold()


def _require_text(value: str, field: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise InvalidVacancy(field)
    return cleaned


def _require_specialization(slug: str) -> str:
    known = known_specializations((slug,))
    if not known:
        raise InvalidVacancy("specialization")
    return known[0]


def _require_skills(skills: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    known = known_skills(skills)
    if not known:
        raise InvalidVacancy("skills")
    return known


def _require_work_formats(
    work_formats: tuple[str, ...] | list[str],
) -> tuple[str, ...]:
    known = known_work_formats(work_formats)
    if not known:
        raise InvalidVacancy("work_formats")
    return known


@dataclass
class EmployeeVacancy:
    id: UUID
    referrer_username: str
    company: str
    title: str
    description: str
    specialization: str
    skills: tuple[str, ...]
    work_formats: tuple[str, ...]
    published_at: datetime
    withdrawn: bool = False
    hidden: bool = False

    @classmethod
    def publish(
        cls,
        *,
        referrer_username: str,
        company: str,
        title: str,
        description: str,
        specialization: str,
        skills: tuple[str, ...] | list[str],
        work_formats: tuple[str, ...] | list[str],
        published_at: datetime,
        vacancy_id: UUID | None = None,
    ) -> EmployeeVacancy:
        return cls(
            id=vacancy_id or uuid4(),
            referrer_username=_require_text(referrer_username, "referrer_username"),
            company=_require_text(company, "company"),
            title=_require_text(title, "title"),
            description=_require_text(description, "description"),
            specialization=_require_specialization(specialization),
            skills=_require_skills(skills),
            work_formats=_require_work_formats(work_formats),
            published_at=published_at,
        )

    @property
    def company_key(self) -> str:
        return collapse_key(self.company, self.title)[0]

    @property
    def title_key(self) -> str:
        return collapse_key(self.company, self.title)[1]

    def is_visible(self) -> bool:
        return not self.withdrawn and not self.hidden


@dataclass
class AggregatedVacancy:
    id: UUID
    source: str
    source_url: str
    company: str
    title: str
    description: str
    specialization: str
    skills: tuple[str, ...]
    work_formats: tuple[str, ...]
    source_reward: str
    checked_on: datetime
    transfer_method: str
    program_requirements: str
    published_at: datetime
    hidden: bool = False

    @classmethod
    def create(
        cls,
        *,
        source: str,
        source_url: str,
        company: str,
        title: str,
        description: str,
        specialization: str,
        skills: tuple[str, ...] | list[str],
        work_formats: tuple[str, ...] | list[str],
        source_reward: str,
        checked_on: datetime,
        transfer_method: str,
        program_requirements: str,
        published_at: datetime,
        vacancy_id: UUID | None = None,
    ) -> AggregatedVacancy:
        return cls(
            id=vacancy_id or uuid4(),
            source=_require_text(source, "source"),
            source_url=_require_text(source_url, "source_url"),
            company=_require_text(company, "company"),
            title=_require_text(title, "title"),
            description=_require_text(description, "description"),
            specialization=_require_specialization(specialization),
            skills=_require_skills(skills),
            work_formats=_require_work_formats(work_formats),
            source_reward=_require_text(source_reward, "source_reward"),
            checked_on=checked_on,
            transfer_method=_require_text(transfer_method, "transfer_method"),
            program_requirements=_require_text(
                program_requirements, "program_requirements"
            ),
            published_at=published_at,
        )

    @property
    def company_key(self) -> str:
        return collapse_key(self.company, self.title)[0]

    @property
    def title_key(self) -> str:
        return collapse_key(self.company, self.title)[1]

    def is_visible(self) -> bool:
        return not self.hidden

from __future__ import annotations

from datetime import UTC, datetime, timedelta
from typing import TypedDict

from reflink.vacancies.adapters.models import (
    AggregatedVacancyModel,
    EmployeeVacancyModel,
)
from reflink.vacancies.domain.model import (
    AggregatedVacancy,
    EmployeeVacancy,
    collapse_key,
)

CHECKED_ON = datetime(2026, 12, 25, 12, 0, tzinfo=UTC)
BASE_PUBLISHED = datetime(2026, 12, 26, 8, 0, tzinfo=UTC)
SIMBIRSOFT_REWARD = "50 000 ₽ за Middle/Senior, 5 000 ₽ за Junior и прочие роли"
SIMBIRSOFT_REQUIREMENTS = (
    "кандидат должен знать о рекомендации, резюме не в открытом "
    "доступе на джоббордах, участник и кандидат — совершеннолетние "
    "граждане РФ"
)
MINDBOX_REQUIREMENTS = (
    "новый кандидат, саморекомендация не считается рекомендацией, "
    "нужно согласие кандидата на передачу данных"
)


def _published(hours_ago: int) -> datetime:
    return BASE_PUBLISHED - timedelta(hours=hours_ago)


class EmployeeSeed(TypedDict):
    referrer_username: str
    company: str
    title: str
    description: str
    specialization: str
    skills: tuple[str, ...]
    work_formats: tuple[str, ...]
    hours_ago: int


class AggregatedSeed(TypedDict):
    source: str
    source_url: str
    company: str
    title: str
    description: str
    specialization: str
    skills: tuple[str, ...]
    work_formats: tuple[str, ...]
    source_reward: str
    transfer_method: str
    program_requirements: str
    hours_ago: int


EMPLOYEE_SEEDS: tuple[EmployeeSeed, ...] = (
    {
        "referrer_username": "anna_mb",
        "company": "Mindbox",
        "title": "Python-разработчик",
        "description": (
            "Пишем платформу лояльности. Нужен человек, который уверенно "
            "работает с Django и PostgreSQL."
        ),
        "specialization": "backend",
        "skills": ("python", "django", "postgresql", "redis"),
        "work_formats": ("remote", "hybrid"),
        "hours_ago": 2,
    },
    {
        "referrer_username": "ivan_mb",
        "company": "Mindbox",
        "title": "Python-разработчик",
        "description": "Та же позиция в соседней команде: API, очереди и интеграции.",
        "specialization": "backend",
        "skills": ("python", "django", "postgresql"),
        "work_formats": ("remote", "hybrid"),
        "hours_ago": 1,
    },
    {
        "referrer_username": "olga_sb",
        "company": "Simbirsoft",
        "title": "Frontend-разработчик",
        "description": "Интерфейсы кабинетов на React и TypeScript.",
        "specialization": "frontend",
        "skills": ("javascript", "typescript", "react", "css"),
        "work_formats": ("hybrid", "office"),
        "hours_ago": 5,
    },
    {
        "referrer_username": "petr_is",
        "company": "iStaff-IT",
        "title": "QA Automation",
        "description": "Автотесты API и UI на pytest и Playwright.",
        "specialization": "qa_automation",
        "skills": ("python", "pytest", "playwright", "sql"),
        "work_formats": ("remote",),
        "hours_ago": 8,
    },
    {
        "referrer_username": "maria_nl",
        "company": "Северные линии",
        "title": "Системный аналитик",
        "description": "Разбор процессов склада и постановка задач команде разработки.",
        "specialization": "system_analytics",
        "skills": ("sql", "jira", "agile"),
        "work_formats": ("office",),
        "hours_ago": 12,
    },
)

AGGREGATED_SEEDS: tuple[AggregatedSeed, ...] = (
    {
        "source": "Mindbox",
        "source_url": "https://jobs.mindbox.ru/referral/",
        "company": "Mindbox",
        "title": "Data Engineer",
        "description": (
            "Сбор и подготовка данных для аналитики продукта. "
            "Витрины, пайплайны, качество данных."
        ),
        "specialization": "data_engineering",
        "skills": ("python", "sql", "airflow", "clickhouse"),
        "work_formats": ("remote", "hybrid"),
        "source_reward": "до 300 000 ₽",
        "transfer_method": "резюме на hr@mindbox.cloud",
        "program_requirements": MINDBOX_REQUIREMENTS,
        "hours_ago": 3,
    },
    {
        "source": "Mindbox",
        "source_url": "https://jobs.mindbox.ru/referral/",
        "company": "Mindbox",
        "title": "Product Manager",
        "description": (
            "Развитие сценариев маркетинговой автоматизации "
            "вместе с аналитиками и разработкой."
        ),
        "specialization": "product_management",
        "skills": ("agile", "jira", "sql"),
        "work_formats": ("hybrid",),
        "source_reward": "до 300 000 ₽",
        "transfer_method": "резюме на hr@mindbox.cloud",
        "program_requirements": MINDBOX_REQUIREMENTS,
        "hours_ago": 6,
    },
    {
        "source": "Simbirsoft",
        "source_url": "https://www.simbirsoft.com/career/friends/",
        "company": "Simbirsoft",
        "title": "Java-разработчик",
        "description": "Серверная разработка корпоративных сервисов на Java и Spring.",
        "specialization": "backend",
        "skills": ("java", "spring", "postgresql", "kafka"),
        "work_formats": ("hybrid", "office"),
        "source_reward": SIMBIRSOFT_REWARD,
        "transfer_method": "форма на странице программы",
        "program_requirements": SIMBIRSOFT_REQUIREMENTS,
        "hours_ago": 4,
    },
    {
        "source": "Simbirsoft",
        "source_url": "https://www.simbirsoft.com/career/friends/",
        "company": "Simbirsoft",
        "title": "Android-разработчик",
        "description": (
            "Мобильное приложение для полевых сотрудников: "
            "офлайн-режим и синхронизация."
        ),
        "specialization": "android",
        "skills": ("kotlin", "android", "git"),
        "work_formats": ("remote", "hybrid"),
        "source_reward": SIMBIRSOFT_REWARD,
        "transfer_method": "форма на странице программы",
        "program_requirements": SIMBIRSOFT_REQUIREMENTS,
        "hours_ago": 9,
    },
    {
        "source": "Simbirsoft",
        "source_url": "https://www.simbirsoft.com/career/friends/",
        "company": "Simbirsoft",
        "title": "Бизнес-аналитик",
        "description": (
            "Сбор требований, пользовательские сценарии и приёмка изменений."
        ),
        "specialization": "business_analytics",
        "skills": ("jira", "sql", "agile"),
        "work_formats": ("office",),
        "source_reward": SIMBIRSOFT_REWARD,
        "transfer_method": "форма на странице программы",
        "program_requirements": SIMBIRSOFT_REQUIREMENTS,
        "hours_ago": 14,
    },
    {
        "source": "iStaff-IT",
        "source_url": "https://istaff-it.com/referral-program",
        "company": "iStaff-IT",
        "title": "DevOps-инженер",
        "description": (
            "Сопровождение Kubernetes-кластеров, CI/CD и наблюдаемость сервисов."
        ),
        "specialization": "devops",
        "skills": ("kubernetes", "docker", "terraform", "linux", "cicd"),
        "work_formats": ("remote",),
        "source_reward": "до 20% оклада",
        "transfer_method": ("резюме, контакты кандидата и координаты рекомендателя"),
        "program_requirements": "предупредить кандидата, что с ним свяжется HR",
        "hours_ago": 7,
    },
    {
        "source": "iStaff-IT",
        "source_url": "https://istaff-it.com/referral-program",
        "company": "iStaff-IT",
        "title": "ML-инженер",
        "description": (
            "Модели ранжирования и внедрение LLM-сценариев в продуктовую аналитику."
        ),
        "specialization": "ml_engineering",
        "skills": ("python", "ml", "pytorch", "llm"),
        "work_formats": ("remote", "hybrid"),
        "source_reward": "до 20% оклада",
        "transfer_method": ("резюме, контакты кандидата и координаты рекомендателя"),
        "program_requirements": "предупредить кандидата, что с ним свяжется HR",
        "hours_ago": 11,
    },
    {
        "source": "iStaff-IT",
        "source_url": "https://istaff-it.com/referral-program",
        "company": "iStaff-IT",
        "title": "UI/UX дизайнер",
        "description": "Проектирование кабинетов и сценариев отклика, макеты в Figma.",
        "specialization": "uiux",
        "skills": ("figma", "agile"),
        "work_formats": ("hybrid", "office"),
        "source_reward": "до 20% оклада",
        "transfer_method": ("резюме, контакты кандидата и координаты рекомендателя"),
        "program_requirements": "предупредить кандидата, что с ним свяжется HR",
        "hours_ago": 16,
    },
)


def seed_vacancies() -> tuple[int, int]:
    employee_created = 0
    aggregated_created = 0
    for raw in EMPLOYEE_SEEDS:
        vacancy = EmployeeVacancy.publish(
            referrer_username=raw["referrer_username"],
            company=raw["company"],
            title=raw["title"],
            description=raw["description"],
            specialization=raw["specialization"],
            skills=raw["skills"],
            work_formats=raw["work_formats"],
            published_at=_published(raw["hours_ago"]),
        )
        model, created = EmployeeVacancyModel.objects.get_or_create(
            referrer_username=vacancy.referrer_username,
            company_key=vacancy.company_key,
            title_key=vacancy.title_key,
            defaults={
                "id": vacancy.id,
                "company": vacancy.company,
                "title": vacancy.title,
                "description": vacancy.description,
                "specialization": vacancy.specialization,
                "skills": list(vacancy.skills),
                "work_formats": list(vacancy.work_formats),
                "published_at": vacancy.published_at,
            },
        )
        if not created and model.work_formats != list(vacancy.work_formats):
            model.work_formats = list(vacancy.work_formats)
            model.save(update_fields=["work_formats"])
        employee_created += int(created)

    for item in AGGREGATED_SEEDS:
        aggregated = AggregatedVacancy.create(
            source=item["source"],
            source_url=item["source_url"],
            company=item["company"],
            title=item["title"],
            description=item["description"],
            specialization=item["specialization"],
            skills=item["skills"],
            work_formats=item["work_formats"],
            source_reward=item["source_reward"],
            checked_on=CHECKED_ON,
            transfer_method=item["transfer_method"],
            program_requirements=item["program_requirements"],
            published_at=_published(item["hours_ago"]),
        )
        company_key, title_key = collapse_key(aggregated.company, aggregated.title)
        aggregated_model, created = AggregatedVacancyModel.objects.get_or_create(
            company_key=company_key,
            title_key=title_key,
            defaults={
                "id": aggregated.id,
                "source": aggregated.source,
                "source_url": aggregated.source_url,
                "company": aggregated.company,
                "title": aggregated.title,
                "description": aggregated.description,
                "specialization": aggregated.specialization,
                "skills": list(aggregated.skills),
                "work_formats": list(aggregated.work_formats),
                "source_reward": aggregated.source_reward,
                "checked_on": aggregated.checked_on,
                "transfer_method": aggregated.transfer_method,
                "program_requirements": aggregated.program_requirements,
                "published_at": aggregated.published_at,
            },
        )
        if not created and aggregated_model.work_formats != list(
            aggregated.work_formats
        ):
            aggregated_model.work_formats = list(aggregated.work_formats)
            aggregated_model.save(update_fields=["work_formats"])
        aggregated_created += int(created)
    return employee_created, aggregated_created

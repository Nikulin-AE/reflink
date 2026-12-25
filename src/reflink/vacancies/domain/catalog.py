from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class CatalogItem:
    slug: str
    label: str


@dataclass(frozen=True)
class SpecializationGroup:
    slug: str
    label: str
    items: tuple[CatalogItem, ...]


SPECIALIZATION_GROUPS: tuple[SpecializationGroup, ...] = (
    SpecializationGroup(
        slug="development",
        label="Разработка",
        items=(
            CatalogItem("backend", "Бэкенд"),
            CatalogItem("frontend", "Фронтенд"),
            CatalogItem("fullstack", "Фулстек"),
            CatalogItem("product_engineer", "Продуктовый инженер"),
            CatalogItem("web", "Веб-разработка"),
            CatalogItem("android", "Android-разработчик"),
            CatalogItem("ios", "iOS-разработчик"),
            CatalogItem(
                "cross_platform_mobile", "Кроссплатформенный мобильный разработчик"
            ),
            CatalogItem("embedded_iot", "Embedded & IoT"),
            CatalogItem("erp", "ERP-разработка"),
            CatalogItem("ai_engineer", "AI-инженер"),
            CatalogItem("architecture", "Архитектура"),
            CatalogItem("engineering_management", "Engineering менеджмент"),
        ),
    ),
    SpecializationGroup(
        slug="product_management",
        label="Продукт и менеджмент",
        items=(
            CatalogItem("product_management", "Product менеджмент"),
            CatalogItem("project_management", "Project менеджмент"),
            CatalogItem("program_management", "Program менеджмент"),
            CatalogItem("delivery_management", "Delivery менеджмент"),
            CatalogItem("management", "Управление"),
        ),
    ),
    SpecializationGroup(
        slug="data_ml",
        label="Данные и ML",
        items=(
            CatalogItem("data_engineering", "Дата-инженер"),
            CatalogItem("data_science", "Data Scientist"),
            CatalogItem("ml_engineering", "ML-инженер"),
            CatalogItem("computer_vision", "Инженер компьютерного зрения"),
            CatalogItem("mlops", "MLOps-инженер"),
            CatalogItem("data_labeling", "AI-тренер / разметчик данных"),
        ),
    ),
    SpecializationGroup(
        slug="analytics",
        label="Аналитика",
        items=(
            CatalogItem("business_analytics", "Бизнес-аналитика"),
            CatalogItem("system_analytics", "Системная аналитика"),
            CatalogItem("data_analytics", "Аналитика данных"),
            CatalogItem("bi_analytics", "BI-аналитик"),
            CatalogItem("product_analytics", "Продуктовый аналитик"),
        ),
    ),
    SpecializationGroup(
        slug="infrastructure_security",
        label="Инфраструктура и безопасность",
        items=(
            CatalogItem("devops", "DevOps"),
            CatalogItem("sre", "SRE-инженер"),
            CatalogItem("platform", "Платформенный инженер"),
            CatalogItem(
                "system_engineering", "Системная инженерия и администрирование"
            ),
            CatalogItem("tech_support", "Техническая поддержка"),
            CatalogItem("cybersecurity", "Кибербезопасность"),
            CatalogItem("appsec", "AppSec-инженер"),
            CatalogItem("pentest", "Пентестер"),
            CatalogItem("soc", "SOC / SecOps аналитик"),
        ),
    ),
    SpecializationGroup(
        slug="qa",
        label="Тестирование",
        items=(
            CatalogItem("qa_automation", "QA Automation"),
            CatalogItem("qa_manual", "Manual QA"),
        ),
    ),
    SpecializationGroup(
        slug="design",
        label="Дизайн",
        items=(
            CatalogItem("uiux", "UI/UX дизайн"),
            CatalogItem("product_design", "Продуктовый дизайн"),
            CatalogItem("ux_research", "UX-исследователь"),
            CatalogItem("graphic_design", "Графический дизайн"),
            CatalogItem("motion_design", "Motion дизайн"),
        ),
    ),
    SpecializationGroup(
        slug="gamedev",
        label="Геймдев",
        items=(
            CatalogItem("game_development", "Разработка игр"),
            CatalogItem("game_design", "Гейм-дизайн"),
            CatalogItem("game_art", "Игровая графика"),
            CatalogItem("game_producer", "Продюсер игр"),
        ),
    ),
    SpecializationGroup(
        slug="marketing",
        label="Маркетинг и креатив",
        items=(
            CatalogItem("marketing", "Маркетинг"),
            CatalogItem("smm", "SMM-менеджер"),
            CatalogItem("seo", "SEO-специалист"),
            CatalogItem("performance_marketing", "Performance-маркетолог"),
            CatalogItem("pr", "PR и коммуникации"),
        ),
    ),
    SpecializationGroup(
        slug="content",
        label="Контент",
        items=(
            CatalogItem("content", "Контент-менеджер / редактор"),
            CatalogItem("copywriting", "Копирайтер"),
            CatalogItem("technical_writing", "Технический писатель"),
        ),
    ),
    SpecializationGroup(
        slug="sales_support",
        label="Клиенты и продажи",
        items=(
            CatalogItem("sales", "Продажи"),
            CatalogItem("customer_support", "Поддержка клиентов"),
            CatalogItem("customer_success", "Customer Success"),
        ),
    ),
    SpecializationGroup(
        slug="people_ops",
        label="Люди и бэк-офис",
        items=(
            CatalogItem("recruiting", "Рекрутинг"),
            CatalogItem("hr", "HR"),
            CatalogItem("finance", "Финансы"),
        ),
    ),
)

WORK_FORMATS: tuple[CatalogItem, ...] = (
    CatalogItem("remote", "Удалённо"),
    CatalogItem("hybrid", "Гибрид"),
    CatalogItem("office", "Офис"),
)

SKILLS: tuple[CatalogItem, ...] = (
    CatalogItem("python", "Python"),
    CatalogItem("django", "Django"),
    CatalogItem("fastapi", "FastAPI"),
    CatalogItem("flask", "Flask"),
    CatalogItem("javascript", "JavaScript"),
    CatalogItem("typescript", "TypeScript"),
    CatalogItem("react", "React"),
    CatalogItem("vue", "Vue.js"),
    CatalogItem("angular", "Angular"),
    CatalogItem("nextjs", "Next.js"),
    CatalogItem("nodejs", "Node.js"),
    CatalogItem("java", "Java"),
    CatalogItem("kotlin", "Kotlin"),
    CatalogItem("spring", "Spring"),
    CatalogItem("csharp", "C#"),
    CatalogItem("dotnet", ".NET"),
    CatalogItem("golang", "Go"),
    CatalogItem("php", "PHP"),
    CatalogItem("ruby", "Ruby"),
    CatalogItem("cpp", "C++"),
    CatalogItem("swift", "Swift"),
    CatalogItem("android", "Android"),
    CatalogItem("ios", "iOS"),
    CatalogItem("flutter", "Flutter"),
    CatalogItem("sql", "SQL"),
    CatalogItem("postgresql", "PostgreSQL"),
    CatalogItem("mysql", "MySQL"),
    CatalogItem("redis", "Redis"),
    CatalogItem("mongodb", "MongoDB"),
    CatalogItem("clickhouse", "ClickHouse"),
    CatalogItem("kafka", "Kafka"),
    CatalogItem("rabbitmq", "RabbitMQ"),
    CatalogItem("elasticsearch", "Elasticsearch"),
    CatalogItem("docker", "Docker"),
    CatalogItem("kubernetes", "Kubernetes"),
    CatalogItem("terraform", "Terraform"),
    CatalogItem("ansible", "Ansible"),
    CatalogItem("aws", "AWS"),
    CatalogItem("gcp", "GCP"),
    CatalogItem("linux", "Linux"),
    CatalogItem("cicd", "CI/CD"),
    CatalogItem("git", "Git"),
    CatalogItem("html", "HTML"),
    CatalogItem("css", "CSS"),
    CatalogItem("graphql", "GraphQL"),
    CatalogItem("rest", "REST"),
    CatalogItem("microservices", "Микросервисы"),
    CatalogItem("airflow", "Airflow"),
    CatalogItem("spark", "Spark"),
    CatalogItem("pandas", "pandas"),
    CatalogItem("pytorch", "PyTorch"),
    CatalogItem("tensorflow", "TensorFlow"),
    CatalogItem("ml", "Machine Learning"),
    CatalogItem("llm", "LLM"),
    CatalogItem("nlp", "NLP"),
    CatalogItem("figma", "Figma"),
    CatalogItem("jira", "Jira"),
    CatalogItem("selenium", "Selenium"),
    CatalogItem("playwright", "Playwright"),
    CatalogItem("pytest", "pytest"),
    CatalogItem("1c", "1С"),
    CatalogItem("sap", "SAP"),
    CatalogItem("excel", "Excel"),
    CatalogItem("tableau", "Tableau"),
    CatalogItem("power_bi", "Power BI"),
    CatalogItem("agile", "Agile"),
    CatalogItem("scrum", "Scrum"),
)


def specialization_index() -> dict[str, CatalogItem]:
    items: dict[str, CatalogItem] = {}
    for group in SPECIALIZATION_GROUPS:
        for item in group.items:
            items[item.slug] = item
    return items


def skill_index() -> dict[str, CatalogItem]:
    return {item.slug: item for item in SKILLS}


def work_format_index() -> dict[str, CatalogItem]:
    return {item.slug: item for item in WORK_FORMATS}


SPECIALIZATIONS = specialization_index()
SKILL_BY_SLUG = skill_index()
WORK_FORMAT_BY_SLUG = work_format_index()


def specialization_label(slug: str) -> str:
    item = SPECIALIZATIONS.get(slug)
    return item.label if item is not None else slug


def skill_label(slug: str) -> str:
    item = SKILL_BY_SLUG.get(slug)
    return item.label if item is not None else slug


def work_format_label(slug: str) -> str:
    item = WORK_FORMAT_BY_SLUG.get(slug)
    return item.label if item is not None else slug


def known_specializations(slugs: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    seen: list[str] = []
    for slug in slugs:
        value = slug.strip()
        if value in SPECIALIZATIONS and value not in seen:
            seen.append(value)
    return tuple(seen)


def known_skills(slugs: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    seen: list[str] = []
    for slug in slugs:
        value = slug.strip()
        if value in SKILL_BY_SLUG and value not in seen:
            seen.append(value)
    return tuple(seen)


def known_work_formats(slugs: tuple[str, ...] | list[str]) -> tuple[str, ...]:
    seen: list[str] = []
    for slug in slugs:
        value = slug.strip()
        if value in WORK_FORMAT_BY_SLUG and value not in seen:
            seen.append(value)
    return tuple(seen)

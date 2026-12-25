# reflink

Рабочее имя продукта: reflink.

Бриф после интервью: [docs/BUSINESS.md](docs/BUSINESS.md).

Архитектура: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

Правила для агента: [AGENTS.md](AGENTS.md).

## Локальный запуск

Нужны Python 3.15, [uv](https://docs.astral.sh/uv/) и Docker.

```bash
cp .env.example .env
docker compose up -d
uv sync
uv run python manage.py migrate
uv run python manage.py runserver 8001
```

Compose поднимает PostgreSQL на порту `5433`, Redis на `6380` и локальное S3-совместимое хранилище на `9000`.

Поиск открывается на [http://127.0.0.1:8001/](http://127.0.0.1:8001/).

Проверка живости: [http://127.0.0.1:8001/health/](http://127.0.0.1:8001/health/).

## Проверки

```bash
uv run ruff check .
uv run ruff format --check .
uv run pyright
uv run lint-imports
uv run pytest tests/unit
uv run pytest tests/integration tests/e2e --ds=config.settings
```

Unit-тесты не поднимают Django. Integration и e2e идут в PostgreSQL.

# reflink

Рабочее имя продукта: reflink.

Бриф после интервью: [docs/BUSINESS.md](docs/BUSINESS.md).

Архитектура: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

Правила для агента: [AGENTS.md](AGENTS.md).

## Локальный запуск

Нужны Python 3.15, [uv](https://docs.astral.sh/uv/) и Docker.

```bash
cp .env.example .env
make install
make up
make migrate
make run
```

Compose поднимает PostgreSQL на порту `5433`, Redis на `6380` и локальное S3-совместимое хранилище на `9000`.

Поиск открывается на [http://127.0.0.1:8001/](http://127.0.0.1:8001/).

Проверка живости: [http://127.0.0.1:8001/health/](http://127.0.0.1:8001/health/).

## Проверки

```bash
make lint               # ruff, mypy, pyright и import-linter
make fmt_check          # проверка форматирования
make test-unit          # unit-тесты, без Django и базы
make test-integration   # integration-тесты на PostgreSQL
make test-e2e           # e2e-сценарии через Django client
make test               # все тесты
```

Unit-тесты не поднимают Django. Integration и e2e идут в PostgreSQL.

# reflink

Рабочее имя продукта: reflink.

Бриф после интервью: [docs/BUSINESS.md](docs/BUSINESS.md).

Архитектура: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

Правила для агента: [AGENTS.md](AGENTS.md).

## Локальный запуск

Нужны Docker и, для проверок на хосте, Python 3.15 с [uv](https://docs.astral.sh/uv/).

```bash
cp infra/.env.example infra/.env
make up
```

Файлы Docker лежат в `infra/`. Compose собирает приложение и поднимает Django на порту `8001`, Celery worker, PostgreSQL на `5433`, Redis на `6380` и локальное S3-совместимое хранилище на `9000`. Миграции применяются при старте контейнера `web`.

`make run` поднимает тот же стек на переднем плане и показывает логи. Остановить стек: `make down`.

Поиск открывается на [http://127.0.0.1:8001/](http://127.0.0.1:8001/).
Демо-вакансии для выдачи: `docker compose --project-directory . --env-file infra/.env -f infra/docker-compose.yml exec web python manage.py seed_vacancies`.
Вход: [http://127.0.0.1:8001/login/](http://127.0.0.1:8001/login/).
Код из письма в режиме разработки печатается в лог контейнера `web`.
Для Google OAuth задайте `GOOGLE_CLIENT_ID` и `GOOGLE_CLIENT_SECRET`, redirect URI: `http://127.0.0.1:8001/login/google/callback/`.
Оператора помечает команда `python manage.py mark_operator email@example.com`.

Проверка живости: [http://127.0.0.1:8001/health/](http://127.0.0.1:8001/health/).

При `DJANGO_DEBUG=true` справа на HTML-страницах появляется Django Debug Toolbar. В Docker Compose он учитывает адрес шлюза контейнера. Во время pytest панель выключена.

Для lint и тестов на хосте по-прежнему нужен `make install`.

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

# reflink agent guide

Product truth: `docs/BUSINESS.md`.
Architecture truth: `docs/ARCHITECTURE.md`.
Inspiration: cosmicpython layered style, adapted to Django. Use cases stay. No message bus.

## Stack

Python 3.15, uv, Django 6.1, PostgreSQL 19, Redis 8, Celery 5.7.
Server-rendered Django: templates, forms, light HTMX.
Code and agent docs in English. UI copy, consents, and `docs/BUSINESS.md` in Russian.

## Layout

```text
src/reflink/
  bootstrap.py
  service_layer/unit_of_work.py
  shared/
  accounts|referrers|vacancies|applications/
    domain/
    service_layer/     # use cases
    adapters/          # Django models, mappers, repositories
    entrypoints/       # views, forms, urls, celery tasks
    views.py           # reads
config/                # settings, urls, celery, wsgi
infra/                 # Dockerfile, Compose, entrypoint, env
tests/unit|integration|e2e
```

## Write path

Entrypoint builds a command dataclass and calls a use case.
Use case opens UoW, loads aggregates through repositories, commits.
Domain and service layer import stdlib only.

## Read path

Entrypoint calls context `views.py`.
`views.py` calls a query repository in `adapters`.

## Hard boundaries

- Django ORM, SQL, Celery, Authlib, S3 clients live in `adapters` or `entrypoints`.
- A context never imports another context's `adapters` or Django models.
- Cross-context writes go through a port to the other context's use case.
- Resume files go through `ResumeStorage`. Download only after an access check.
- Payments, status emails, parsers, and bank links stay out of the pilot.

## Tests

- Unit: domain and use cases with `FakeRepository` and `FakeUnitOfWork`. No Django.
- Integration: repositories, UoW, views on PostgreSQL.
- E2E: pilot scenarios through Django client.

## Checks

Use Makefile targets. Do not call `uv run` for lint or tests.

- Install: `make install`
- Format: `make fmt` / `make fmt_check`
- Lint: `make lint`
- Unit: `make test-unit`
- Integration: `make test-integration`
- E2E: `make test-e2e`
- All tests: `make test`

## Skills

- New scenario: `.cursor/skills/add-use-case/SKILL.md`
- Product check: `.cursor/skills/check-brief/SKILL.md`
- Pilot readiness: `.cursor/skills/run-pilot-checks/SKILL.md`

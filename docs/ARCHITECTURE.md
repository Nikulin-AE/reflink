# reflink architecture

Decisions locked on 26 December 2026. Product rules stay in `docs/BUSINESS.md`.
Layer names follow [cosmicpython/code](https://github.com/cosmicpython/code). Commands go through use cases. There is no message bus and no domain-event bus.

## Style

Modular monolith, clean architecture, CQRS-lite, DDD aggregates.

Django is the delivery and persistence framework. Domain and use cases do not import Django, Celery, Redis, or S3 clients.

## Contexts

| Context | Aggregates | Responsibility |
| --- | --- | --- |
| `accounts` | `Account` | Email OTP, Google OAuth, session, operator flag |
| `referrers` | `ReferrerApplication`, `Referrer` | Application, username, company, publish right |
| `vacancies` | `EmployeeVacancy`, `AggregatedVacancy` | Publications, aggregation cards, search reads |
| `applications` | `Application` | Resume apply, statuses, file access, one apply per company + title |

Operator is an `Account` with `is_operator`. Aggregated cards address username `reflink`.

A collapsed employee card is a read model from `vacancies/views.py`. It is not an aggregate.

## Layers inside a context

```text
src/reflink/<context>/
  domain/          entities, value objects, domain errors, repository ports
  service_layer/   use cases
  adapters/        Django models, mappers, repositories, external clients
  entrypoints/     Django views, forms, urls, Celery tasks
  views.py         read queries
```

Shared:

- `src/reflink/bootstrap.py` wires UoW, adapters, and use cases
- `src/reflink/service_layer/unit_of_work.py` holds the UoW API
- `src/reflink/shared/` holds UUIDs, base errors, shared protocols

## Write and read

Write: entrypoint -> use case -> UoW + aggregate repository -> `uow.commit()`.

Read: entrypoint -> `views.py` -> query repository.

UoW API: `with uow:`, repositories on the UoW, explicit `commit()`, rollback on exit. Django transaction lives inside `_commit()`.

Celery tasks are entrypoints. Use cases call ports such as `TaskQueue` or `EmailSender`. Enqueue happens through `transaction.on_commit`.

## Persistence and files

Django models and SQL live only in `adapters`.
Each write repository maps model <-> aggregate.
Resume bytes live in S3-compatible storage in Russia. Local substitute: MinIO.
The database stores object key, filename, size, and content type.

## Auth and jobs

Django sessions. OTP hashes in Redis: 6 digits, 10 minute TTL, 5 attempts, 60 second resend.
Google OAuth through Authlib. OTP email is the only outbound mail, sent by a Celery worker.

## Invariants the code must keep

- One email, one account.
- Username: 3-32 chars, latin letters, digits, `_`. Reserved: `reflink`, `admin`, `operator`.
- Collapse and apply uniqueness use trimmed, case-insensitive company + title.
- One account, one application per company + title, across card types.
- A referrer sees only applications addressed to them.
- After reject, resume download for that reviewer stops.
- Time in DB is UTC. Pilot UI shows `Europe/Moscow`.

## Tests

`tests/unit`: domain and use cases with `FakeRepository` and `FakeUnitOfWork`.
`tests/integration`: adapters, UoW, views on PostgreSQL.
`tests/e2e`: pilot flows from `docs/BUSINESS.md` section 19.

## Out of this contour

Django scaffold, Compose files, and CI land in the next step, against this document.
Production host and SMTP stay open.

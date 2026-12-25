---
name: add-use-case
description: Adds a reflink use case across domain, service_layer, adapters, entrypoints, and FakeRepository unit tests. Use when implementing a brief scenario or a new command.
---

# Add use case

## Steps

1. Name the context and use case from `docs/BUSINESS.md`.
   Done when the scenario, actor, and success/fail outcomes are written down.
2. Add command dataclass, domain changes, and repository port methods.
   Done when invariants live on the aggregate.
3. Implement the use case in `service_layer` with UoW and `commit()`.
   Done when the use case has no Django imports.
4. Add `tests/unit` with `FakeRepository` and `FakeUnitOfWork`.
   Done when success and the main domain error both fail first, then pass.
5. Ask infra-writer path: adapter, mapper, entrypoint, bootstrap.
   Done when the write path is reachable from a view or Celery task.
6. Run `make lint` and `make test-unit`.
   Done when lint passes and unit tests cover success and the main domain error.

## Unit test sketch

```python
def test_submit_application_rejects_duplicate():
    uow = FakeUnitOfWork()
    SubmitApplication(uow)(cmd)
    with pytest.raises(ApplicationAlreadyExists):
        SubmitApplication(uow)(cmd)
```

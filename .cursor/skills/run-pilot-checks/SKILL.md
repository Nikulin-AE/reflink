---
name: run-pilot-checks
description: Runs the 14 reflink pilot readiness checks from docs/BUSINESS.md section 19. Use when verifying a flow or asking whether the pilot is ready.
---

# Run pilot checks

## Steps

1. Read `docs/BUSINESS.md` section 19.
   Done when all 14 items are listed.
2. Execute available e2e tests with `make test-e2e` or Django client flows.
   Done when each item is pass, fail, or not built, with evidence.
3. Confirm forbidden pilot features are absent.
   Done when payments, status emails, parser, and bank links are checked.
4. Return the checklist and the first failing item.
   Done when the user can see what still blocks pilot readiness.

# Engineering practices

![Quality gates](../assets/04-quality-gates.png)

I am the only engineer, so the safety net has to be automated.

## What runs

Tests run against MySQL 8; production is MariaDB.

| Check | Notes |
|---|---|
| Pint | Code style, checked on commit and in CI, where it blocks the deploy |
| Larastan | Level 5, no baseline file. New debt cannot hide. |
| Pest feature tests | `RefreshDatabase`, seeded once per run, every test rolls back. Role suites live in `tests/Feature/Roles/<Role>/`. |
| Architecture tests | Tenancy bypass counts, and Arabic/English translation-key parity. |
| Secret scanning | gitleaks and detect-secrets on every commit, and again in CI, where a hit blocks the deploy. |
| Browser tests | A real browser, in a CI job of their own that never blocks a deploy. |

## Tests are written to be read

- Each `it()` name states the rule. `// Given`, `// When`, `// Then` comments mark the parts where it helps, in plain Pest with no BDD framework.
- Files are named after the feature they protect, never after how a bug was found.
- Browser tests select mainly by `data-test` attributes, not CSS classes or `wire:click`, so restyling cannot break them.
- The test database is in memory, so every run starts clean.
- Parallel sessions use separate databases and cannot trample each other.

## Rules that are not obvious from code

Written down once, so I do not rediscover them:

- Arabic input goes through a normalizer. Word counting functions return 0 for Arabic.
- Relations are snake_case.
- A one-off data fix is a throwaway script run on production and kept out of the repository, so the codebase does not collect dead commands.
- Tables on a phone become labelled cards, never a sideways scroll.

## Shipping

- CI runs on a self-hosted GitHub Actions runner with capped CPU and memory, so it costs no hosted minutes. It runs the tests a change touches, and the full suite when config, database, dependencies or the workflow change. Architecture tests run in full before every push and again in CI.
- Push to main runs CI and deploys. A commit that only touches tests skips the deploy.
- A feature users should know about gets an announcement file (a login popup and an entry in the in-app guide). A small fix gets an Arabic changelog entry.
- The schema is loaded from a dump in tests, which keeps hundreds of old migrations out of every run.

## Observability

Errors go through the Sentry SDK to a self-hosted GlitchTip. A feature-usage page shows which screens people open, so I build what is used.

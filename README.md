![Church platform architecture](assets/00-banner.png)

# Church Platform: architecture

A multi-tenant church membership system that I designed, built and run alone for a regional network of 24 churches. It has been in production since 2023, with 1,000+ users (about 20 active on a typical day). The whole interface is Arabic and right-to-left.

This repository is an architecture write-up. The application code and all data are private.

**Sole engineer:** design, backend, interface, deployment, support. A volunteer project, built alongside my computer science degree.

## In 60 seconds

| | |
|---|---|
| Problem | Church records lived in spreadsheets and paper, with duplicates and no access control |
| System | Laravel monolith: one admin panel and six installable phone apps, Arabic right-to-left |
| Stack | PHP 8.4, Laravel 13, Filament 5, Livewire, Alpine, Tailwind 4, MariaDB (MySQL 8 in tests), Meilisearch |
| Scale | 24 churches on one install, 1,000+ users, about 20 active daily |
| Quality | About 2,900 Pest tests, Larastan level 5 with no baseline, architecture and browser tests |
| Operations | Push to deploy through CI, point-in-time database recovery, encrypted offsite copies, error tracking, health checks |

Scale is small. The interesting parts are tenancy, messy data, phone performance and running it alone.

## Key decisions

| Decision | Why | What it costs |
|---|---|---|
| [One database, row-level tenancy](docs/decisions.md#1-one-database-row-level-tenancy) | People and families cross church lines | Isolation lives in application code |
| [Filament for desk, own apps for phone](docs/decisions.md#2-filament-for-the-desk-livewire-and-alpine-for-the-phone) | Two very different ways of working | Two UI layers |
| [Optimistic Livewire, no SPA](docs/decisions.md#3-make-the-phone-apps-feel-instant-without-leaving-livewire) | Taps went from about 1 s to under 65 ms (throttled test) | State in two places |
| [One container](docs/decisions.md#4-one-container-managed-by-coolify) | One operator | Single point of failure |
| [Checks instead of a reviewer](docs/decisions.md#5-automated-checks-instead-of-a-reviewer) | No second pair of eyes | Upfront strictness |
| [Match the old tool before replacing it](docs/decisions.md#6-replace-an-existing-tool-only-after-matching-its-output) | Users trusted its output | Kept some odd rules |

## Architecture

![Hosting](assets/01-hosting.png)

![Roles and surfaces](assets/03-roles-and-surfaces.png)

## Tenancy

![Tenancy](assets/02-tenancy.png)

Global scope by default; every place that removes it is registered and counted by a test. Details: [docs/tenancy.md](docs/tenancy.md).

## Rules that differ per service

Churches do not run their services the same way, so behaviour is set per service and inherited by the classes under it: who takes servant attendance, who opens a session, one session per group or per class, who adds members or gives points, which phone numbers a servant sees, and when an absence raises an alert. The service leader sets them from the phone or the admin panel, and the form shows which value a blank rule follows. One class of rules serves both screens, so they cannot disagree.

## Quality and shipping

![Quality gates](assets/04-quality-gates.png)

Details: [docs/engineering-practices.md](docs/engineering-practices.md).

## Backups and recovery

The database can be restored to any second in roughly the last 13 days. Uploaded files are not part of this: they are copied by the twice-daily pull.

| Copy | How often | Protects against |
|---|---|---|
| Full physical backup, no downtime | nightly | a corrupted database |
| Binary log (every change, in order) | every 5 minutes | mistakes between two full backups |
| Encrypted offsite copy | with each of the above | losing the server |
| Pull to a second machine | twice daily | losing the server and the offsite account |

A restore drill, run by hand, downloads the offsite copy and rebuilds it in a throwaway database. Why this shape: [decision 7](docs/decisions.md#7-point-in-time-recovery-instead-of-a-replica).

## Running it alone

- **Safe deploys:** migrations run before the app serves, and the container refuses to start if they fail. CI waits for the platform's verdict, so a rolled-back deploy is reported as one.
- **Monitoring:** health checks, a scheduler monitor, a separate backup watchdog and a dead-man ping that alerts when backups stop.
- **Account protection:** two-factor is mandatory for super admins; public links are rate limited or signed.
- **Messy data:** Excel import with column mapping, Arabic text normalisation, duplicate matching and merge.
- **Self-service with review:** a family corrects its own details through a private link, and the church approves the changes before they apply.

## Known limits

- One server, no replica. Recovery means restoring from backup by hand, and losing the server can cost the last 5 minutes of database changes, and more of uploaded files.
- Tenancy is not enforced by the database itself.
- Attendance needs a connection.
- Browser tests do not block a release.
- Bus factor of one.

## Screens

![Phone apps](assets/05-screens.png)

![Admin panel](assets/06-admin.png)

## Privacy

This is a pastoral system, so its data is sensitive. The application code and all data are private. Every screen here shows generated demo data.

## Also in this account

- [alreserve-architecture](https://github.com/deviengeorge/alreserve-architecture): a live hotel booking platform with four supplier integrations.

## Contact

Devien George, full-stack engineer, Cairo (EET, UTC+2). Open to full-time or contract remote work. [deviengeorge.com](https://deviengeorge.com)

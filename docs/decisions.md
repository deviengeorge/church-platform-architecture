# Decision records

Each one: the problem, what I chose, what I passed over, and what it costs.

## 1. One database, row-level tenancy

- **Problem:** 24 churches, with people and families that cross church lines.
- **Chose:** one schema, a `church_id` on church-owned rows, a global Eloquent scope.
- **Passed over:** a database or schema per church. Cross-church relatives, confessors and regional reporting would all become cross-database work.
- **Cost:** isolation is enforced by application code, not by the database. The scope does nothing without a signed-in user, so guest pages and jobs must filter for themselves. Every bypass is registered and counted by a test ([tenancy.md](tenancy.md)).

## 2. Filament for the desk, Livewire and Alpine for the phone

- **Problem:** office staff need dense tables and forms. Priests and servants need a few fast screens.
- **Chose:** Filament for the admin panel, hand-built installable web apps for phones, sharing policies and services.
- **Passed over:** forcing the panel onto phones, or native apps with a separate API.
- **Cost:** two UI layers to maintain, and no offline attendance yet.

## 3. Make the phone apps feel instant without leaving Livewire

- **Problem:** every tap waited on a server round trip: 0.96 to 1.74 s on throttled Slow 4G with a 4x slower CPU.
- **Chose:** optimistic updates with rollback, renderless actions, Alpine for view-only changes, append-only paging.
- **Passed over:** a rewrite as a single-page app. Prefetch on touch was measured and dropped (under 40 ms gain).
- **Result:** the same taps take 35 to 65 ms. The server still validates and authorises every write.
- **Cost:** some state now lives in two places, so each screen needs a browser test.

## 4. One container, managed by Coolify

- **Problem:** one person operates it.
- **Chose:** nginx, php-fpm, scheduler and queue worker under supervisor in one image. Queue, cache and sessions in the database.
- **Passed over:** Kubernetes, separate workers, Redis.
- **Cost:** one server is a single point of failure, and web and background work scale together.

## 5. Automated checks instead of a reviewer

- **Problem:** nobody reviews my changes.
- **Chose:** Larastan with no baseline, strict Eloquent outside production, architecture tests, a tested schema dump.
- **Passed over:** a PHPStan baseline, which hides new debt among old.
- **Result:** loading the schema dump cut a test run's setup from 127 s to 18 s.
- **Cost:** browser tests are too slow and variable to block a deploy, so they report separately.

## 6. Replace an existing tool only after matching its output

- **Problem:** a priest rota was produced by a separate tool that people trusted.
- **Chose:** port it into the platform and compare against its real output before switching.
- **Result:** all 90 seats of a real month matched.
- **Cost:** some of the old tool's odd rules were kept on purpose.

## 7. Point-in-time recovery instead of a replica

- **Problem:** a daily dump loses up to a day, and a mistake is only noticed later.
- **Chose:** MariaDB binary log plus nightly physical backups, shipped encrypted offsite.
- **Passed over:** a replica, which copies a bad delete within seconds and on one server dies with it. Moving to PostgreSQL only for its backup tooling.
- **Result:** turning it on took about a minute of maintenance. Restore rehearsed before and after.
- **Cost:** restoring is manual, and failover is not automatic.

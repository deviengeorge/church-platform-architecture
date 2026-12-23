![Church platform architecture](assets/00-banner.png)

# Church Platform: architecture

A multi-tenant church membership system that I designed, built and run alone for a regional network of 24 churches. It has been in production since 2023, with 1,000+ users (about 20 active on a typical day). The whole interface is Arabic and right-to-left.

This repository is an architecture write-up. The application code and all data are private.

**My role:** sole engineer. Design, backend, interface, deployment, support, 2,500+ commits. It is a volunteer project, built alongside my computer science degree.

## At a glance

| | |
|---|---|
| Scale | 24 churches on one install, 1,000+ users, about 20 active daily |
| Stack | PHP 8.4, Laravel 13, Filament 5, Livewire, Tailwind 4. MySQL/MariaDB. Meilisearch through Laravel Scout. |
| Access | Per-church roles (Spatie Permission), passkey and authenticator 2FA |
| Quality | About 2,700 Pest tests in 430 files, Larastan level 5 with no baseline, architecture tests, browser tests |
| Hosting | One container (nginx, php-fpm, scheduler, queue worker) built and deployed by Coolify on push to main |

## What it does

![Roles and surfaces](assets/03-roles-and-surfaces.png)

| Area | Highlights |
|---|---|
| Families and people | Family tree with married children linked to their parents' family, duplicate finder and merge, missing-data report, Excel import and export |
| Visits | Schedule per priest, priority flags (ill, homebound), calendar feed to phones |
| Confession | Public self-booking link, walk-in register, calendar, reminders |
| Gatherings | Rosters, QR attendance and ID cards, points, absence follow-up, end-of-year promotion |
| Church life | Liturgy schedules, monastery priest rosters with PDF export, birthdays and anniversaries today, push notifications |
| Administration | Roles per church, feature-usage statistics, in-app announcements |

## Screens

![Phone apps](assets/05-screens.png)

![Admin panel](assets/06-admin.png)

All screens show generated demo data.

## The hard parts

### 1. Isolating 24 churches in one database

Each user sees only the churches they work in. Isolation is a global Eloquent scope applied to every model that belongs to a church, so a forgotten `where` clause cannot leak another church's families. The harder part is the exceptions: a priest's confessors, relatives who attend another church, and guest and signed-link pages are all legitimate reasons to drop the scope. Every bypass is listed in a file with an exact count, and an architecture test fails if a new one appears without review.

![Tenancy](assets/02-tenancy.png)

Details: [docs/tenancy.md](docs/tenancy.md).

### 2. Data that was never clean

The source was spreadsheets and paper. People appear twice under spelling variants, and families are linked loosely. The system has a duplicate finder and merge, a missing-data report, Arabic text normalization on input, and an Excel import with a log, so an administrator can clean data without an engineer.

### 3. Users who are not at a desk

Priests and servants use phones. There are six role-specific phone apps beside the admin panel. Each screen has to handle empty, loading, disabled and no-permission states, tables collapse into labelled cards on a phone, and every record with a gap offers the fix, such as a call or WhatsApp to the person.

### 4. One engineer, no safety net

With nobody to review my changes, the tests have to catch what a reviewer would. See [docs/engineering-practices.md](docs/engineering-practices.md).

## How it runs

![Hosting](assets/01-hosting.png)

A push to main runs CI (Larastan and Pest). If it passes, Coolify builds a multi-stage image and swaps the container. A commit that only touches tests does not deploy. New features are announced to staff inside the app, and small fixes go into an Arabic changelog.

![Quality gates](assets/04-quality-gates.png)

## Privacy

This is a pastoral system, so its data is sensitive. Demo screenshots in my portfolio use generated data only. Nothing here comes from production.

## Also in this account

- [alreserve-architecture](https://github.com/deviengeorge/alreserve-architecture): a live hotel booking platform with four supplier integrations.

## Contact

Devien George, full-stack engineer, Cairo (EET, UTC+2). Open to full-time or contract remote work. [deviengeorge.com](https://deviengeorge.com)

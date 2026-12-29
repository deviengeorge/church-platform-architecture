# Tenancy

![Tenancy](../assets/02-tenancy.png)

One install serves many churches, and a user only ever sees the churches they work in.

## How it works

- Models that belong to a church use a `BelongsToChurch` trait, which applies a `ChurchScope` global scope.
- The scope filters by `workChurchIds()` for the signed-in user. A `null` result means the user sees everything, which is how regional roles work.
- Roles are checked through methods on the user (`isAdmin()`, `isAnyPriest()` and so on) or `hasAnyRole()`. Policies use the `$user` argument they are given and never `auth()->user()`. That makes a policy testable without a session.
- Outside production, models are strict. Lazy loading and silently dropped attributes throw, so a leaky query or a typo'd attribute fails in a test, not in front of a priest.

## Why exceptions exist

Some code must cross church lines on purpose:

- A priest's confessors, selected by a verified priest and a verified person.
- A person's relatives, who may attend another church.
- Matching and merging people across churches (finding a namesake).
- Scheduled jobs: birthday and anniversary notifications, reminders.
- Guest and signed-link pages, where there is no logged-in user.

## The guard on the guard

Exceptions are where leaks hide, so they are counted.

1. `tests/Arch/church-scope-bypasses.php` lists every file that drops the scope, with an exact count, and reasons for the less obvious ones.
2. `ChurchScopeBypassTest` scans the app and compares. A new bypass, or a changed count, fails the pre-push check, and fails CI when a change selects that test. It counts removals of the global scope; queries that pick a church explicitly are not counted.
3. To pass, you review the new bypass the same way as the others (does it re-add a church filter, key off a validated id, serve a guest, or show other churches on purpose?) and then raise the count deliberately.

A tenancy audit on 2026-10-27 re-reviewed every existing bypass against that checklist.

## Other safeguards

- A role says what you may do; your home or supervised churches say where. Someone who is a secretary at one church has no power at another.
- Livewire never holds an Eloquent collection in a public property, because public properties are client-visible state. A test suite replays known Livewire exploit payloads.
- Access-hole tests, and a change-audit log recording who changed what.
- Passkey and authenticator two-factor authentication.

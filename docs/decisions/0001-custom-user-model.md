# 0001 — Use a custom user model

## Status

Accepted

## Date

2026-12-08

## Context

Django's default user model is difficult to change after the first migration.
StudyLoop needs a unique email and will later add profile data such as timezone,
weekly goals, and streaks.

## Decision

Create `accounts.User` extending `AbstractUser` before the first migration and
set `AUTH_USER_MODEL = "accounts.User"`.

## Consequences

- Email can be unique from day one.
- Profile fields can be added safely later.
- The custom user must exist before the first migration.
- Admin must register the custom user explicitly.

## Alternatives considered

- Use Django's default `User` and add a profile model only.
- Create a fully custom `AbstractBaseUser` model.

The first was rejected because changing the user model later is painful.
The second was deferred because `AbstractUser` is sufficient for the MVP.

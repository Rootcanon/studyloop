# 0002 — Use PostgreSQL from day one

## Status

Accepted

## Date

2026-12-08

## Context

Django defaults to SQLite, which is convenient for tutorials but differs from
production. StudyLoop needs reliable concurrency, JSON fields, indexing, and
eventual full-text search.

## Decision

Use PostgreSQL 17 for local development and production.

## Consequences

- Local setup requires a PostgreSQL server and credentials.
- CI must provide a PostgreSQL service.
- Development and production use the same database engine.
- SQLite-specific behavior will not hide bugs.

## Alternatives considered

- SQLite for development and PostgreSQL for production.
- MySQL or MariaDB.

SQLite was rejected because it would hide production differences.
MySQL was rejected because PostgreSQL is the Django-recommended production
database and has stronger features for this project.

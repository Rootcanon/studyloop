# 0005 — Use URL namespaces with app_name

## Status
Accepted

## Date
2026-12-12

## Context
Multiple apps will eventually define URLs with the same names (e.g.,
`home`, `detail`, `list`). Without namespaces, `reverse()` and
`{% url %}` would be ambiguous.

## Decision
Set `app_name = "core"` in `core/urls.py` and reference URLs as
`core:home`, `core:catalog`, etc. in templates and views.

## Consequences
- `reverse("core:home")` and `{% url 'core:home' %}` are unambiguous.
- Future apps (accounts, courses, etc.) can use their own namespaces.
- Template links are slightly more verbose but explicit.

## Alternatives considered
- No `app_name`, rely on unique URL names only: rejected because name
  collisions are likely as the project grows.

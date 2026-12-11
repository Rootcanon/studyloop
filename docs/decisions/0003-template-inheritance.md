# 0003 — Use Django template inheritance

## Status
Accepted

## Date
2026-12-12

## Context
Each page (home, catalog, 404, 500) was repeating the same HTML shell:
DOCTYPE, html/head/body tags, viewport meta, and navigation links. This
violated DRY and made global changes error-prone.

## Decision
Create `core/templates/core/base.html` with `{% block title %}` and
`{% block content %}`. Child templates (`home.html`, `catalog.html`,
`404.html`, `500.html`) extend `base.html` and fill only their unique
blocks.

## Consequences
- Shared navigation, footer, and head defined once.
- Child templates are short and page-specific.
- Changing the site header requires editing one file.
- Slight indirection for new developers learning `{% extends %}`.

## Alternatives considered
- Repeat full HTML in every template: rejected because it is not DRY.
- Use a front-end framework with layout components: rejected because we
  are server-rendered Django templates for Phase 1.

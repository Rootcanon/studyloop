# 0004 — Place error handlers in root URLconf

## Status
Accepted

## Date
2026-12-12

## Context
Custom 404 and 500 templates were created, but Django did not render them.
Initially `handler404` and `handler500` were placed in `core/urls.py`.

## Decision
Define `handler404` and `handler500` in `config/urls.py` (the root
URLconf), referencing view functions in `core.views`.

## Consequences
- Django respects custom error pages when `DEBUG = False`.
- `handler404(request, exception)` signature is correct for 404s.
- `handler500(request)` signature is correct for 500s.
- In development (`DEBUG = True`), Django still shows its own debug
  pages; this is expected and not a bug.

## Alternatives considered
- Keep handlers in `core/urls.py`: rejected because Django only reads
  `handler404`/`handler500` from the root URLconf.

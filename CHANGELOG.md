# Changelog

All notable changes to StudyLoop will be documented in this file.

## [Unreleased]

### Added

- Custom user model with unique email
- Django admin registration for the custom user
- PostgreSQL database configuration
- Environment-based settings via `django-environ`
- Health check endpoint at `/health/`
- Home page view and template at `/`
- Course catalog placeholder view and template at `/catalog/`
- Base template with site-wide navigation (`base.html`)
- Custom 404 and 500 error pages
- Named URLs with `app_name = "core"` namespace
- `reverse()`-based redirect view at `/go-home/`

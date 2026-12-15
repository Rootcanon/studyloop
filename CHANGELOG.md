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

### Phase 2 — Models & Database

- `Course` model with title, description, owner, and timestamps
- `Lesson` model with course, title, content, order, and unique course-order constraint
- `Enrollment` model tracking student-course relationships with unique student-course constraint
- `Quiz` model with one-to-one lesson link, title, description, and passing score
- `Question` model with multiple-choice options (A-D), correct answer, points, and order
- `ReviewItem` model for SM-2-inspired spaced repetition (interval, repetition, ease_factor, due_date)
- `Streak` model for daily study tracking (current_streak, longest_streak, last_study_date)
- Six database migrations (0001–0006) applied to PostgreSQL
- 16 model tests covering all models, all passing
- Admin registration for all six models

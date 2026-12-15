# StudyLoop

**Learn. Recall. Repeat.**

StudyLoop is a Django learning platform that turns course content into a
daily study plan using spaced repetition, quizzes, streaks, and instructor
analytics.

## The problem

Most learning platforms track completion, not retention. StudyLoop focuses on
what learners can actually recall.

## Current features

- Custom user model with unique email
- Django admin access
- PostgreSQL database connection
- Environment-based configuration via `.env`
- Health check endpoint at `/health/`
- Home page and course catalog placeholder
- Shared base template with navigation
- Custom 404 and 500 error pages
- `Course`, `Lesson`, `Enrollment`, `Quiz`, `Question`, `ReviewItem`, and `Streak` models
- Admin registration for all data models
- 16 model tests, all passing

## Planned features

- Course catalog UI with search and filters (models exist, views pending)
- Roadmap-style course pages
- Text lesson and quiz views (models exist, templates pending)
- Spaced-repetition review queue UI (ReviewItem model exists, view pending)
- Student dashboard with streaks (Streak model exists, UI pending)
- Email reminders via Celery
- Instructor analytics
- Certificates with public verification
- Dockerized production deployment

## Tech stack

- Python 3.15.2
- Django 6.1.4
- PostgreSQL 17
- Redis + Celery (planned)
- Bootstrap 5 + custom CSS (planned)
- Docker + Caddy (planned)

## Quick start

### Prerequisites

- Python 3.15+
- PostgreSQL 17+
- Git

### Setup

```powershell
git clone <repository-url>
cd <your-cloned-folder>
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
# Edit .env with your PostgreSQL credentials and SECRET_KEY
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Then open: `http://127.0.0.1:8000/health/`

### Health check

Request:
```
GET /health/
```
Expected response:
```
{
  "status": "ok",
  "service": "studyloop"
}
```


## Project structure

- `config/` — project settings and root URLs
- `accounts/` — custom user model
- `core/` — views, URLs, templates, and data models (Course, Lesson, Enrollment, Quiz, Question, ReviewItem, Streak)
- `docs/decisions/` — architecture decision records

## Documentation

- [Changelog](CHANGELOG.md)
- [Decision records](docs/decisions/)

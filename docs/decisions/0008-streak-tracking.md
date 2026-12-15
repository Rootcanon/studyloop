# 0008 — Daily study streak tracking via Streak model

## Status
Accepted

## Date
2026-12-16

## Context
StudyLoop includes streaks as a motivation feature — students earn a streak for studying on consecutive days.

## Decision
Create a `Streak` model with a OneToOneField to `settings.AUTH_USER_MODEL`:

- `current_streak` (default 0)
- `longest_streak` (default 0)
- `last_study_date` (nullable)

## Consequences
- One streak record per student (enforced by OneToOneField).
- Streak increment/reset logic will be implemented in Phase 3+ when a student completes a lesson or quiz.
- Ordering by `-current_streak` enables leaderboard-style queries later.

## Alternatives considered
- Store streak as fields on the custom `User` model: rejected because it keeps the user model focused on auth and keeps streak logic separate and reusable.
- Separate `DailyStudyLog` model to compute streaks on demand: considered for accuracy, but a denormalized `Streak` model is simpler for reads and sufficient for MVP.

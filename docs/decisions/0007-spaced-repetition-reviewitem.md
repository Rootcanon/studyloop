# 0007 — SM-2-inspired spaced repetition via ReviewItem model

## Status
Accepted

## Date
2026-12-16

## Context
StudyLoop's core differentiator is spaced repetition — learners review content at increasing intervals based on how well they remember it. We need a model to track when each lesson or question is due for review.

## Decision
Create a `ReviewItem` model with SM-2-inspired fields:

- `student` FK to `settings.AUTH_USER_MODEL`
- `lesson` FK (nullable) or `question` FK (nullable) — one of the two is set
- `interval` (days until next review)
- `repetition` (how many times reviewed)
- `ease_factor` (SM-2 ease factor, default 2.5)
- `due_date` (when the item is due)
- `last_reviewed` (nullable)
- `unique_together` on `["student", "lesson"]` and `["student", "question"]`

## Consequences
- A single ReviewItem can track either a lesson or a question, not both simultaneously.
- SM-2 algorithm logic (calculating new interval, repetition, ease_factor) will be implemented in Python methods or a service layer in Phase 3+.
- `nullable=True` on both lesson and question FKs allows flexibility but requires application-level validation that exactly one is set.

## Alternatives considered
- Separate `LessonReview` and `QuestionReview` models: rejected because a single `ReviewItem` with nullable FKs is simpler and shares the same scheduling logic.
- Store review state as JSON on the user model: rejected because it loses queryability (can't efficiently find "all items due today").

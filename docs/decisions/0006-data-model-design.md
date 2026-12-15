# 0006 — Data model design for courses, lessons, quizzes, and enrollment

## Status
Accepted

## Date
2026-12-16

## Context
StudyLoop needs a data model for courses, lessons, quizzes, questions, and student enrollment. These are the core domain entities of the learning platform.

## Decision
Create the following models in `core/models.py`:

- `Course`: title, description, owner (FK to `settings.AUTH_USER_MODEL`), timestamps
- `Lesson`: course FK, title, content, order, unique course-order constraint
- `Enrollment`: student FK, course FK, enrolled_at, completed, completed_at, unique student-course constraint
- `Quiz`: lesson OneToOneField, title, description, passing_score
- `Question`: quiz FK, question_text, options A-D, correct_option, points, order, unique quiz-order constraint

## Consequences
- All content models belong to `core` app for simplicity in Phase 2.
- `unique_together` constraints prevent duplicate data at the database level.
- `owner` on Course links content to instructors via `settings.AUTH_USER_MODEL`.
- `Enrollment.completed` flag allows tracking course completion per student.

## Alternatives considered
- Separate `content` app for Course/Lesson: rejected to keep Phase 2 simple; can be split later.
- GenericForeignKey for Quiz/Question: rejected because explicit foreign keys are clearer and enforce referential integrity.

from django.contrib import admin

from .models import Course, Lesson, Enrollment, Quiz, Question, ReviewItem, Streak


# Register your models here.
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "created_at", "updated_at")
    search_fields = ("title", "description")
    list_filter = ("owner",)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("title", "course", "order")
    search_fields = ("title", "course__title")
    list_filter = ("course",)
    list_editable = ("order",)


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ("student", "course", "enrolled_at", "completed")
    list_filter = ("completed", "course")
    search_fields = ("student__username", "course__title")


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ("title", "lesson", "passing_score")
    list_filter = ("lesson__course",)
    search_fields = ("title", "lesson__title")


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_text", "quiz", "correct_option", "points", "order")
    list_filter = ("quiz", "correct_option")
    search_fields = ("question_text",)
    list_editable = ("correct_option", "points", "order")


@admin.register(ReviewItem)
class ReviewItemAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "lesson",
        "question",
        "due_date",
        "interval",
        "ease_factor",
    )
    list_filter = ("due_date", "student")
    search_fields = ("student__username",)
    list_editable = ("interval", "ease_factor")


@admin.register(Streak)
class StreakAdmin(admin.ModelAdmin):
    list_display = ("student", "current_streak", "longest_streak", "last_study_date")
    list_filter = ("last_study_date",)
    search_fields = ("student__username",)

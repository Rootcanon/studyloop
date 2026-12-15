from django.test import TestCase
from django.contrib.auth import get_user_model
from datetime import date

from .models import Course, Lesson, Enrollment, Quiz, Question, ReviewItem, Streak


# Create your tests here.
# 3 tests
class CourseModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username="test_user",
            email="test@example.com",
            password="test123_password",
        )

    def test_course_creation(self):
        course = Course.objects.create(
            title="Django Basics",
            description="Learn Django from scratch",
            owner=self.user,
        )

        self.assertEqual(course.title, "Django Basics")
        self.assertEqual(course.owner, self.user)
        self.assertEqual(str(course), "Django Basics")

    def test_course_ordering(self):
        Course.objects.create(title="First Course", owner=self.user)
        Course.objects.create(title="Second Course", owner=self.user)
        courses = Course.objects.all()
        self.assertEqual(courses[0].title, "Second Course")

    def test_description_can_be_blank(self):
        course = Course.objects.create(
            title="No Description",
            owner=self.user,
        )
        self.assertEqual(course.description, "")


# 2 tests
class LessonModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(
            username="test_user",
            email="test@example.com",
            password="test123_password",
        )

        self.course = Course.objects.create(
            title="Django Basics",
            description="Learn Django",
            owner=self.user,
        )

    def test_lesson_creation(self):
        lesson = Lesson.objects.create(
            course=self.course,
            title="Introduction",
            content="Welcome to Django!",
            order=1,
        )

        self.assertEqual(lesson.title, "Introduction")
        self.assertEqual(lesson.course, self.course)
        self.assertEqual(str(lesson), "Django Basics — Introduction")

    def test_lesson_ordering(self):
        Lesson.objects.create(
            course=self.course, title="Lesson A", content="A", order=1
        )
        Lesson.objects.create(
            course=self.course, title="Lesson B", content="B", order=2
        )

        lessons = self.course.lessons.all()
        self.assertEqual(lessons[0].title, "Lesson A")
        self.assertEqual(lessons[1].title, "Lesson B")


# 2 tests
class EnrollmentModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.student = User.objects.create_user(
            username="student1",
            email="student1@example.com",
            password="testpass123",
        )
        self.teacher = User.objects.create_user(
            username="teacher1",
            email="teacher1@example.com",
            password="testpass123",
        )
        self.course = Course.objects.create(
            title="Django Basics",
            owner=self.teacher,
        )

    def test_enrollment_creation(self):
        enrollment = Enrollment.objects.create(
            student=self.student,
            course=self.course,
        )
        self.assertEqual(enrollment.student, self.student)
        self.assertEqual(enrollment.course, self.course)
        self.assertFalse(enrollment.completed)
        self.assertEqual(str(enrollment), "student1 — Django Basics")

    def test_unique_student_course(self):
        Enrollment.objects.create(student=self.student, course=self.course)
        with self.assertRaises(Exception):
            Enrollment.objects.create(student=self.student, course=self.course)


# 1 test
class QuizModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.teacher = User.objects.create_user(
            username="teacher_quiz",
            email="teacher_quiz@example.com",
            password="testpass123",
        )
        self.course = Course.objects.create(
            title="Django Basics",
            owner=self.teacher,
        )
        self.lesson = Lesson.objects.create(
            course=self.course,
            title="Introduction",
            content="Welcome to Django!",
            order=1,
        )

    def test_quiz_creation(self):
        quiz = Quiz.objects.create(
            lesson=self.lesson,
            title="Intro Quiz",
            description="Test your knowledge",
            passing_score=70,
        )
        self.assertEqual(quiz.title, "Intro Quiz")
        self.assertEqual(quiz.lesson, self.lesson)
        self.assertEqual(quiz.passing_score, 70)
        self.assertEqual(str(quiz), "Quiz: Intro Quiz")


# 2 tests
class QuestionModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.teacher = User.objects.create_user(
            username="teacher_q",
            email="teacher_q@example.com",
            password="testpass123",
        )
        self.course = Course.objects.create(
            title="Django Basics",
            owner=self.teacher,
        )
        self.lesson = Lesson.objects.create(
            course=self.course,
            title="Introduction",
            content="Welcome!",
            order=1,
        )
        self.quiz = Quiz.objects.create(
            lesson=self.lesson,
            title="Intro Quiz",
        )

    def test_question_creation(self):
        question = Question.objects.create(
            quiz=self.quiz,
            question_text="What is Django?",
            option_a="A web framework",
            option_b="A database",
            option_c="A language",
            option_d="An editor",
            correct_option="A",
            points=2,
            order=1,
        )
        self.assertEqual(question.question_text, "What is Django?")
        self.assertEqual(question.correct_option, "A")
        self.assertEqual(question.points, 2)
        self.assertEqual(str(question), "What is Django?")

    def test_unique_quiz_order(self):
        Question.objects.create(
            quiz=self.quiz,
            question_text="Q1",
            option_a="A",
            option_b="B",
            option_c="C",
            option_d="D",
            correct_option="A",
            order=1,
        )
        with self.assertRaises(Exception):
            Question.objects.create(
                quiz=self.quiz,
                question_text="Q2",
                option_a="A",
                option_b="B",
                option_c="C",
                option_d="D",
                correct_option="B",
                order=1,
            )


# 3 tests
class ReviewItemModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.student = User.objects.create_user(
            username="reviewer",
            email="reviewer@example.com",
            password="testpass123",
        )
        self.teacher = User.objects.create_user(
            username="teacher_r",
            email="teacher_r@example.com",
            password="testpass123",
        )
        self.course = Course.objects.create(
            title="Django Basics",
            owner=self.teacher,
        )
        self.lesson = Lesson.objects.create(
            course=self.course,
            title="Introduction",
            content="Welcome!",
            order=1,
        )
        self.quiz = Quiz.objects.create(
            lesson=self.lesson,
            title="Intro Quiz",
        )
        self.question = Question.objects.create(
            quiz=self.quiz,
            question_text="What is Django?",
            option_a="A web framework",
            option_b="A database",
            option_c="A language",
            option_d="An editor",
            correct_option="A",
            order=1,
        )

    def test_review_item_for_lesson(self):
        review = ReviewItem.objects.create(
            student=self.student,
            lesson=self.lesson,
            interval=1,
            repetition=0,
            ease_factor=2.5,
            due_date=date.today(),
        )
        self.assertEqual(review.student, self.student)
        self.assertEqual(review.lesson, self.lesson)
        self.assertEqual(review.interval, 1)

    def test_review_item_for_question(self):
        review = ReviewItem.objects.create(
            student=self.student,
            question=self.question,
            interval=3,
            repetition=2,
            ease_factor=2.2,
            due_date=date.today(),
        )
        self.assertEqual(review.question, self.question)
        self.assertEqual(review.interval, 3)

    def test_unique_student_lesson(self):
        ReviewItem.objects.create(
            student=self.student,
            lesson=self.lesson,
            interval=1,
            repetition=0,
            ease_factor=2.5,
            due_date=date.today(),
        )
        with self.assertRaises(Exception):
            ReviewItem.objects.create(
                student=self.student,
                lesson=self.lesson,
                interval=2,
                repetition=0,
                ease_factor=2.5,
                due_date=date.today(),
            )


# 3 tests
class StreakModelTest(TestCase):
    def setUp(self):
        User = get_user_model()
        self.student = User.objects.create_user(
            username="streak_student",
            email="streak@example.com",
            password="testpass123",
        )

    def test_streak_creation(self):
        streak = Streak.objects.create(
            student=self.student,
            current_streak=5,
            longest_streak=10,
        )
        self.assertEqual(streak.student, self.student)
        self.assertEqual(streak.current_streak, 5)
        self.assertEqual(streak.longest_streak, 10)
        self.assertEqual(str(streak), "streak_student — streak: 5")

    def test_default_values(self):
        streak = Streak.objects.create(student=self.student)
        self.assertEqual(streak.current_streak, 0)
        self.assertEqual(streak.longest_streak, 0)
        self.assertIsNone(streak.last_study_date)

    def test_one_streak_per_student(self):
        Streak.objects.create(student=self.student)
        with self.assertRaises(Exception):
            Streak.objects.create(student=self.student)

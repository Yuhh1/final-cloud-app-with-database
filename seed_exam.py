from onlinecourse.models import Course, Lesson, Question, Choice, Enrollment
from django.contrib.auth import get_user_model
from django.utils.timezone import now

User = get_user_model()
student, created = User.objects.get_or_create(username="exam_student", defaults={"first_name": "Student"})
if created:
    student.set_password("LocalStudent2026!")
    student.save()
course, _ = Course.objects.get_or_create(name="Django Mock Exam", defaults={"description": "Practice Django assessment", "pub_date": now().date()})
Lesson.objects.get_or_create(course=course, order=0, defaults={"title": "Django basics", "content": "Learn models, views, and templates."})
Enrollment.objects.get_or_create(course=course, user=student)
for prompt, correct, wrong, points in [
    ("Which class defines a Django model?", "models.Model", "forms.Form", 50),
    ("Which component renders HTML?", "Template", "Migration", 50),
]:
    question, _ = Question.objects.get_or_create(course=course, content=prompt, defaults={"grade": points})
    Choice.objects.get_or_create(question=question, content=correct, defaults={"is_correct": True})
    Choice.objects.get_or_create(question=question, content=wrong, defaults={"is_correct": False})
print("Mock exam ready. Student username: exam_student")

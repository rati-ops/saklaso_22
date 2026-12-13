
from django.core.management.base import BaseCommand
from django.db import transaction
from faker import Faker
from something_app.models import Classroom, Student


class Command(BaseCommand):
    help = "Create 100 fake students"

    def handle(self, *args, **kwargs):
        fake = Faker()

        classroom = Classroom.objects.get(name="python backend")

        students = []

        for _ in range(100):
            students.append(Student(first_name=fake.first_name(), last_name=fake.last_name(), age=fake.random_int(min=18, max=40), classroom=classroom))

        with transaction.atomic():
            Student.objects.bulk_create(students)

        self.stdout.write(self.style.SUCCESS("100 students created successfully!"))

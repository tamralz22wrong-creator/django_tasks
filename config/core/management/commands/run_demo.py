from django.core.management.base import BaseCommand
from django.db import transaction

from core.models import Student


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}


class Command(BaseCommand):
    help = "Demonstrate Django Signals, Transactions, and Python Iterators"

    def handle(self, *args, **options):
        self.demonstrate_signal()
        self.demonstrate_transaction_rollback()
        self.demonstrate_iterator()

    def demonstrate_signal(self):
        self.stdout.write("\n========== Django Signals Demo ==========")

        student = Student.objects.create(name="Ahmed")

        self.stdout.write(f"Student created: {student.name}")

    def demonstrate_transaction_rollback(self):
        self.stdout.write("\n========== Transaction Rollback Demo ==========")

        try:
            with transaction.atomic():
                student = Student.objects.create(
                    name="Rollback Student"
                )

                self.stdout.write(
                    f"Student created inside transaction: {student.name}"
                )

                raise Exception("Simulating rollback")

        except Exception as error:
            self.stdout.write(f"Exception caught: {error}")

        exists = Student.objects.filter(
            name="Rollback Student"
        ).exists()

        self.stdout.write(
            f"Does student exist after rollback? {exists}"
        )

    def demonstrate_iterator(self):
        self.stdout.write("\n========== Rectangle Iterator Demo ==========")

        rectangle = Rectangle(5, 3)

        for item in rectangle:
            self.stdout.write(str(item))
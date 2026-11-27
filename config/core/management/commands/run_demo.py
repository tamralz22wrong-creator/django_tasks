from django.db import transaction
from core.models import Student


def demonstrate_signal():
    print("\n========== Django Signals Demo ==========")

    student = Student.objects.create(name="Ahmed")

    print(f"Student created: {student.name}")


def demonstrate_transaction_rollback():
    print("\n========== Transaction Rollback Demo ==========")

    try:
        with transaction.atomic():
            student = Student.objects.create(
                name="Rollback Student"
            )

            print(f"Student created inside transaction: {student.name}")

            raise Exception("Simulating an error to trigger rollback")

    except Exception as error:
        print(f"Exception caught: {error}")

    exists = Student.objects.filter(
        name="Rollback Student"
    ).exists()

    print(f"Does student exist after rollback? {exists}")


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}


def demonstrate_iterator():
    print("\n========== Rectangle Iterator Demo ==========")

    rectangle = Rectangle(5, 3)

    for item in rectangle:
        print(item)


if __name__ == "__main__":
    demonstrate_signal()
    demonstrate_transaction_rollback()
    demonstrate_iterator()
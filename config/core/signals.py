import time
import threading

from django.db import connection
from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Student


@receiver(post_save, sender=Student)
def student_saved(sender, instance, **kwargs):
    print("signal started")
    time.sleep(3)
    print("signal Thread:", threading.current_thread().name)
    print("inside atomic_block:", connection.in_atomic_block)
    print("signal finished")
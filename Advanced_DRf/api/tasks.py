from celery import shared_task
import time

@shared_task
def greet_user(name):
    time.sleep(5)
    print(f"Hello {name}, welcome to Django!")
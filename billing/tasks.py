from celery import shared_task
from django.core.mail import send_mail


@shared_task
def send_invoice(email, message):

    send_mail(
        subject="Purchase Invoice",
        message=message,
        from_email="store@test.com",
        recipient_list=[email],
        fail_silently=True,
    )
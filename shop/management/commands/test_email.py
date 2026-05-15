from django.conf import settings
from django.core.mail import send_mail
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Send one test email using the current Django email settings."

    def add_arguments(self, parser):
        parser.add_argument("to_email", help="Receiver email address")

    def handle(self, *args, **options):
        to_email = options["to_email"]

        if "smtp" in settings.EMAIL_BACKEND and not settings.EMAIL_HOST_USER:
            raise CommandError("EMAIL_HOST_USER is empty. Add it to .env first.")

        if "smtp" in settings.EMAIL_BACKEND and not settings.EMAIL_HOST_PASSWORD:
            raise CommandError("EMAIL_HOST_PASSWORD is empty. Add your app password to .env first.")

        sent_count = send_mail(
            subject="ShopEase test email",
            message="SMTP is working. Your Django project can send email now.",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[to_email],
            fail_silently=False,
        )

        self.stdout.write(self.style.SUCCESS(f"Sent {sent_count} email to {to_email}"))

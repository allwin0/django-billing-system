from threading import Thread
from django.core.mail import EmailMessage


class EmailService:

    @staticmethod
    def send_invoice(customer_email, pdf_path):

        Thread(
            target=EmailService._send_mail,
            args=(customer_email, pdf_path),
            daemon=True
        ).start()

    @staticmethod
    def _send_mail(customer_email, pdf_path):

        email = EmailMessage(

            subject="Billing Invoice",

            body="""
Dear Customer,

Thank you for shopping with us.

Please find your invoice attached.

Regards,
Billing System
""",

            to=[customer_email]

        )

        email.attach_file(pdf_path)

        email.send(fail_silently=False)
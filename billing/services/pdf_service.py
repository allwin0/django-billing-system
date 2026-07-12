import os

from django.conf import settings

from django.template.loader import get_template

from xhtml2pdf import pisa


class PDFService:

    @staticmethod
    def generate_invoice(bill, items):

        template = get_template("billing/invoice.html")

        html = template.render({

            "bill": bill,

            "items": items

        })

        folder = os.path.join(settings.MEDIA_ROOT, "invoices")

        os.makedirs(folder, exist_ok=True)

        pdf_path = os.path.join(

            folder,

            f"Invoice_{bill.id}.pdf"

        )

        with open(pdf_path, "wb") as pdf:

            pisa.CreatePDF(

                html,

                dest=pdf

            )

        return pdf_path
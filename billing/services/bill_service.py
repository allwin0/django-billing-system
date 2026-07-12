from decimal import Decimal
from products.models import Product
from billing.models import Bill, BillItem
from billing.helper import calculate_balance_denominations
from billing.services.pdf_service import PDFService
from billing.services.email_service import EmailService



class BillingService:
    @staticmethod
    def generate_bill(data):
        try:
            customer_email = data['customer_email']
            paid_amount = data['paid_amount']
            products = data['products']
            denominations = data['denominations']
            subtotal = Decimal('0.00')
            total_tax = Decimal('0.00')

            bill = Bill.objects.create(
                customer_email=customer_email,
                paid_amount=paid_amount,
                subtotal=0,
                tax_amount=0,
                grand_total=0,
                balance_amount=0
            )

            for item in products:
                product = Product.objects.get(product_id=item['product_id'])
                quantity = item['quantity']
                unit_price = product.price
                tax_percentage = product.tax_percentage
                item_subtotal = unit_price * quantity
                item_tax = item_subtotal * (tax_percentage / 100)
                item_total = item_subtotal + item_tax

                subtotal += item_subtotal
                total_tax += item_tax

                BillItem.objects.create(
                    bill=bill,
                    product=product,
                    quantity=quantity,
                    unit_price=unit_price,
                    tax_percentage=tax_percentage,
                    tax_amount=item_tax,
                    total_amount=item_total,
                )

                product.available_stock -= quantity
                product.save()

            
            grand_total = subtotal + total_tax
            balance = paid_amount - grand_total

            balance_denominations = calculate_balance_denominations(
                balance,
                denominations
            )

            bill.subtotal = subtotal
            bill.tax_amount = total_tax
            bill.grand_total = grand_total
            bill.balance_amount = balance
            bill.balance_denominations = balance_denominations
            bill.save()

            items = BillItem.objects.filter(bill=bill)
            pdf_path = PDFService.generate_invoice(bill, items)

            try:
                EmailService.send_invoice(customer_email, pdf_path)
                print('PDF Generated and Email Sent')
            except Exception as e:
                print(e)


            return {
                'status': True,
                'grand_total': grand_total,
                'bill_id': bill.id,
                'balance': balance,
                'balance_denominations': balance_denominations,
                'message': 'Bill generated successfully'
            }
        except Exception as e:
            return {
                'status': False,
                'message': str(e)
            }
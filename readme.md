# Billing System

A simple Billing System developed using **Python**, **Django**, and **Django REST Framework**. The application allows users to generate customer bills, calculate taxes, determine balance denominations, generate invoice PDFs, send invoices asynchronously via email, and view previous customer purchases.

---

# Project Setup

## 1. Clone the Repository

```bash
git clone <repository_url>
cd billing_system
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 5. Configure Environment Variables

Create a file named **.env** in the project root (same location as `manage.py`).

Example:

```env
EMAIL_HOST_USER=your_email@gmail.com
EMAIL_HOST_PASSWORD=your_gmail_app_password
EMAIL_HOST=(HOST Domain)
EMAIL_PORT=(Port Number)
```

### Gmail Configuration

1. Enable **2-Step Verification** for your Gmail account.
2. Generate a **Google App Password**.
3. Use the generated App Password as `EMAIL_HOST_PASSWORD`.

> **Note:** Do not use your normal Gmail password.

---

## 6. Apply Database Migrations

```bash
python manage.py makemigrations

python manage.py migrate
```

---

## 7. Create Superuser

```bash
python manage.py createsuperuser
```

Enter:

- Username
- Email
- Password

---

## 8. Seed Product Data

Login to Django Admin:

```
http://127.0.0.1:8000/admin/
```

Add products manually with the following fields:

- Product Name
- Product ID
- Available Stock
- Unit Price
- Tax Percentage

> **Note:** Product data is managed through Django Admin as allowed in the assignment.

---

## 9. Run the Project

```bash
python manage.py runserver
```

Open:

```
http://127.0.0.1:8000/
```

---

# Application Flow

## Billing Page

- Enter Customer Email.
- Add one or more purchased products.
- Enter quantity for each product.
- Enter available shop denominations.
- Enter customer paid amount.
- Click **Generate Bill**.

The system will:

- Validate purchased products.
- Calculate subtotal.
- Calculate tax.
- Calculate grand total.
- Calculate customer balance.
- Calculate balance denominations.
- Update available stock.
- Save bill details.
- Save purchased products.
- Generate Invoice PDF.
- Send Invoice Email asynchronously.
- Redirect to Invoice Page.

---

## Invoice Page

Displays:

- Customer Email
- Purchased Products
- Unit Price
- Quantity
- Purchase Price
- Tax Percentage
- Tax Amount
- Total Price
- Total Price Without Tax
- Total Tax
- Net Price
- Rounded Amount
- Paid Amount
- Balance Payable
- Balance Denominations

Available actions:

- Print Invoice
- Download PDF
- Send Email

---

## Purchase History

Users can:

- Search customer by email.
- View previous purchases.
- Open previous invoices.

---

# Features

- Product Management (Django Admin)
- Customer Billing
- Dynamic Product Selection
- Tax Calculation
- Balance Calculation
- Balance Denomination Calculation
- Automatic Stock Update
- Invoice Generation
- PDF Invoice Generation
- Email Invoice
- Purchase History
- Customer Search
- AJAX-Based Billing
- REST API
- Service Layer Architecture

---

# Technology Stack

## Backend

- Python 3.9
- Django 4.2
- Django REST Framework

## Frontend

- HTML5
- CSS3
- JavaScript
- AJAX (Fetch API)

## Database

- SQLite3

## PDF Generation

- xhtml2pdf

## Email

- Django SMTP
- Gmail SMTP
- Background Thread

---

# Project Structure

```
billing_system/

│── billing/
│   ├── migrations/
│   ├── services/
│   │   ├── billing_service.py
│   │   ├── pdf_service.py
│   │   └── email_service.py
│   ├── helper.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
│── products/
│
│── templates/
│   └── billing/
│
│── static/
│
│── media/
│   └── invoices/
│
│── billing_system/
│
│── manage.py
│── requirements.txt
│── README.md
│── .env
```

---

# API

## Generate Bill

```
POST /api/generate-bill/
```

Request Body:

```json
{
    "customer_email": "customer@gmail.com",
    "paid_amount": 3000,
    "products": [
        {
            "product_id": "P001",
            "quantity": 2
        }
    ],
    "denominations": {
        "500": 5,
        "100": 10,
        "50": 5,
        "20": 10,
        "10": 20,
        "5": 10,
        "2": 20,
        "1": 100
    }
}
```

---

# Assumptions

- Products are maintained through Django Admin.
- Invoice PDF is generated after successful bill creation.
- Invoice email is sent asynchronously using a background thread.
- Balance denominations are calculated using available shop denominations.
- SQLite is used for development.

---

# Future Improvements

- PostgreSQL Support
- Celery + Redis for Background Email Processing
- Authentication & Authorization
- Customer Management Module
- Product CRUD Interface
- Sales Dashboard
- Reports & Analytics
- Excel Export
- Docker Deployment

---

# Developer

**Allwin Raj**

Python Full Stack Developer

---

# Thank You
from io import BytesIO

import weasyprint
from celery import shared_task
from django.conf import settings
from django.core.mail import EmailMessage
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string

from orders.models import Order


@shared_task
def payment_completed(order_id):
    order = get_object_or_404(Order, pk=order_id)
    subject = f'My Shop = Invoice no. {order.pk}'
    message = 'Please, find attached the invoice for your recent purchase.'
    email = EmailMessage(
        subject,
        message,
        'admin@mail.ru',
        [order.email]
    )
    html = render_to_string('orders/order/pdf.html', {'order': order})
    out = BytesIO()
    stylesheets = [weasyprint.CSS(settings.STATIC_ROOT / 'css/pdf.css')]
    weasyprint.HTML(string=html).write_pdf(out, stylesheets=stylesheets)
    email.attach(f'order_{order.pk}.pdf', out.getvalue(), 'application/pdf')
    email.send()
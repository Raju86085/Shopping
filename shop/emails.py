from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string


def get_order_email_context(order):
    return {"order": order, "items": order.items.all()}


def send_customer_confirmation(order):
    context = get_order_email_context(order)
    text_body = render_to_string("shop/emails/order_confirmation.txt", context)
    html_body = render_to_string("shop/emails/order_confirmation.html", context)

    email = EmailMultiAlternatives(
        subject=f"ShopEase - Order #{order.id} confirmed",
        body=text_body,
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[order.email],
    )
    email.attach_alternative(html_body, "text/html")
    return email.send(fail_silently=False)


def send_admin_notification(order):
    context = get_order_email_context(order)

    email = EmailMultiAlternatives(
        subject=f"[ShopEase] New order #{order.id} - ${order.total}",
        body=render_to_string("shop/emails/admin_notification.txt", context),
        from_email=settings.DEFAULT_FROM_EMAIL,
        to=[settings.ADMIN_ORDER_EMAIL],
    )
    return email.send(fail_silently=False)


def send_order_emails(order):
    send_customer_confirmation(order)
    send_admin_notification(order)

import requests
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
import os
from .models import BorrowingOrder


@receiver(post_save, sender=BorrowingOrder)
def notify_admin_on_new_borrowing(sender, instance, created, **kwargs):
    if created:
        token = os.getenv('TOKEN')
        chat_id = os.getenv('CHAT_ID')

        message = (
            f"📚 <b>New order!</b>\n\n"
            f"👤 User email: {instance.user.email}\n"
            f"📖 Book: {instance.book.title}\n"
            f"📅 Return Date: {instance.expected_return_date}\n"
            f"💰 Daily fee: ${instance.book.daily_fee:.2f}\n"
        )

        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": message,
            "parse_mode": "HTML"
        }

        try:
            response = requests.post(url, data=payload, timeout=5)
            response.raise_for_status()
        except Exception as e:
            print(f"Telegram notification error: {e}")

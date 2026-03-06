import requests
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import BorrowingOrder


@receiver(post_save, sender=BorrowingOrder)
def notify_admin_on_new_borrowing(sender, instance, created, **kwargs):
    if created:
        token = "6780711222:AAHJY_R6HdeFXXk_5YgXRvDDSkoSYZQON1k"
        chat_id = 1357991513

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

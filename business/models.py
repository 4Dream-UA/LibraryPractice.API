from django.db import models
from django.utils.translation import gettext_lazy as _
from django.conf import settings


class Book(models.Model):
    class CoverIs(models.TextChoices):
        SOFT = "ST", _("Soft")
        HARD = "HD", _("Hard")

    title = models.CharField(max_length=255)
    author = models.CharField(max_length=255)
    cover = models.CharField(
        max_length=2,
        choices=CoverIs.choices,
        default=CoverIs.HARD,
    )
    inventory = models.PositiveIntegerField()
    daily_fee = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.title} | {self.author}"


class BorrowingOrder(models.Model):
    borrow_date = models.DateField(auto_now_add=True)
    expected_return_date = models.DateField()
    actual_return_date = models.DateField(null=True, blank=True, default=None)
    book = models.ForeignKey(Book, on_delete=models.SET_NULL, null=True, blank=False)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=False)

    @property
    def is_active(self):
        return self.actual_return_date is None

    @property
    def total_cost(self):
        end_date = self.actual_return_date if self.actual_return_date else self.expected_return_date
        duration = end_date - self.borrow_date
        days = max(duration.days, 1)

        return self.book.daily_fee * days

    def save(self, *args, **kwargs):
        if not self.pk:
            if self.book.inventory <= 0:
                raise ValidationError("Out of stock.")
            self.book.inventory -= 1
            self.book.save()

        else:
            old_instance = BorrowingOrder.objects.get(pk=self.pk)
            if old_instance.actual_return_date is None and self.actual_return_date is not None:
                self.book.inventory += 1
                self.book.save()

        super().save(*args, **kwargs)

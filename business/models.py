from django.db import models
from django.utils.translation import gettext_lazy as _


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

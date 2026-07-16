from django.db import models
from resources.models import Resource
from django.contrib.auth import get_user_model
from datetime import date

User = get_user_model()


class Borrow(models.Model):

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Approved", "Approved"),
        ("Rejected", "Rejected"),
        ("Returned", "Returned"),
        ("Overdue", "Overdue"),
    ]

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    resource = models.ForeignKey(
        Resource,
        on_delete=models.CASCADE
    )

    borrow_date = models.DateField(auto_now_add=True)

    return_date = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    @property
    def is_overdue(self):

        if (
            self.return_date
            and self.status == "Approved"
            and self.return_date < date.today()
        ):
            return True

        return False

    @property
    def days_left(self):

        if self.return_date:

            return (self.return_date - date.today()).days

        return None

    def __str__(self):

        return f"{self.user.username} - {self.resource.name}"
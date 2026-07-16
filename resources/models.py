from django.db import models


class Resource(models.Model):

    name = models.CharField(max_length=200)

    category = models.CharField(max_length=100)

    quantity = models.PositiveIntegerField(default=1)

    available = models.PositiveIntegerField(default=1)

    image = models.ImageField(
        upload_to="resources/",
        blank=True,
        null=True
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
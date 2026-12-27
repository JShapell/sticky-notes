from django.db import models


class Note(models.Model):
    """A sticky note"""

    title = models.CharField(max_length=255)
    content = models.TextField()

    COLOR_CHOICES = [
        ("yellow", "Yellow"),
        ("pink", "Pink"),
        ("blue", "Blue"),
        ("green", "Green"),
    ]

    color = models.CharField(
        max_length=10, choices=COLOR_CHOICES, default="yellow"
    )

    def __str__(self):
        return self.title

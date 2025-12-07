from django.conf import settings
from django.db import models


class Task(models.Model):
    PRIORITY_CHOICES = [
        ("low", "Низкий"),
        ("medium", "Средний"),
        ("high", "Высокий"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks",
    )
    title = models.CharField("Заголовок", max_length=255)
    description = models.TextField("Описание", blank=True)
    due_date = models.DateField("Срок выполнения", null=True, blank=True)
    priority = models.CharField(
        "Приоритет",
        max_length=10,
        choices=PRIORITY_CHOICES,
        default="medium",
    )
    is_completed = models.BooleanField("Выполнено", default=False)
    created_at = models.DateTimeField("Создано", auto_now_add=True)

    class Meta:
        ordering = ["is_completed", "due_date", "-priority"]

    def __str__(self):
        return self.title

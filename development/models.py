"""Deníkové zápisy rodiče i Sebastiana (reflexe, postřehy). Cíle rozvoje přibudou v kroku 10."""
from django.conf import settings
from django.db import models

from core.models import Activity, Player
from shared.enums import Role


class JournalEntry(models.Model):
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name="journal_entries")
    date = models.DateField()
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    author_role = models.CharField(max_length=16, choices=Role.choices)
    activity = models.ForeignKey(
        Activity, on_delete=models.SET_NULL, null=True, blank=True, related_name="journal_entries"
    )
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "journal_entry"
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"{self.date:%d. %m. %Y} – {self.get_author_role_display()}"

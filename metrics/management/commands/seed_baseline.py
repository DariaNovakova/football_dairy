from django.core.management.base import BaseCommand

from metrics.seed.loader import load_baseline


class Command(BaseCommand):
    help = "Nahraje profil Sebastiana a baseline aktivity 26. a 28. 11. 2026 (idempotentně)."

    def handle(self, *args, **options):
        player = load_baseline()
        count = player.activities.count()
        self.stdout.write(self.style.SUCCESS(f"Baseline nahrána: {player}, aktivit: {count}."))

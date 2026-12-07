from django.core.management.base import BaseCommand

from metrics.catalog_sync import sync_metric_catalog


class Command(BaseCommand):
    help = "Zapíše katalog metrik ze shared/metric_catalog.py do databáze."

    def handle(self, *args, **options):
        count = sync_metric_catalog()
        self.stdout.write(self.style.SUCCESS(f"Katalog metrik: {count} položek."))

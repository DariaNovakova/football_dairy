"""Zajistí, že každé připojení používá schéma football_dairy (vytvoří ho, pokud chybí)."""
from django.conf import settings
from django.db.backends.signals import connection_created
from django.dispatch import receiver


@receiver(connection_created)
def use_project_schema(sender, connection, **kwargs):
    # Servisní připojení Django (vytváření testovací DB) (NAME None → DB "postgres"): tam schéma netvoříme.
    if connection.vendor != "postgresql" or connection.settings_dict.get("NAME") in (None, "", "postgres"):
        return
    schema = settings.DB_SCHEMA
    with connection.cursor() as cursor:
        cursor.execute(f'CREATE SCHEMA IF NOT EXISTS "{schema}"')
        cursor.execute(f'SET search_path TO "{schema}"')

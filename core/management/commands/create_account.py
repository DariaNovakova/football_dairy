import getpass

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError

from core.models import Player, PlayerAccess
from shared.enums import Role


class Command(BaseCommand):
    help = "Vytvoří (nebo aktualizuje) účet rodiče či hráče. Heslo se zadává interaktivně."

    def add_arguments(self, parser):
        parser.add_argument("username")
        parser.add_argument("--role", choices=Role.values, required=True)
        parser.add_argument("--password", help="Jen pro skripty; jinak se zeptá.")

    def handle(self, username, role, password=None, **options):
        player = Player.objects.order_by("id").first()
        if player is None:
            raise CommandError("Nejdřív spusť seed_baseline (chybí hráč).")
        password = password or getpass.getpass(f"Heslo pro {username}: ")
        user, created = get_user_model().objects.get_or_create(username=username)
        user.set_password(password)
        user.is_staff = role == Role.PARENT
        user.save()
        PlayerAccess.objects.update_or_create(user=user, defaults={"player": player, "role": role})
        verb = "Vytvořen" if created else "Aktualizován"
        self.stdout.write(self.style.SUCCESS(f"{verb} účet {username} ({role})."))

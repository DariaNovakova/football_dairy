from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = "core"
    verbose_name = "Deník – základ"

    def ready(self):
        from config import db_schema  # noqa: F401  (registruje signál pro schéma)

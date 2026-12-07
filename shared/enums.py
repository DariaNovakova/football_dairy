"""Jediný zdroj číselníků. Ostatní moduly je importují, nikdy nekopírují."""
from django.db import models


class ActivityType(models.TextChoices):
    TEAM_TRAINING = "team_training", "Týmový trénink"
    INDIVIDUAL_TRAINING = "individual_training", "Individuální trénink"
    FRIENDLY_PLAY = "friendly_play", "Volná hra"
    MATCH = "match", "Zápas"
    GOALKEEPER_ACTIVITY = "goalkeeper_activity", "Brankářská aktivita"
    ATHLETICS_TRAINING = "athletics_training", "Atletický trénink"
    ATHLETICS_COMPETITION = "athletics_competition", "Atletické závody"
    RECOVERY = "recovery", "Regenerace"


class Foot(models.TextChoices):
    LEFT = "L", "Levá"
    RIGHT = "R", "Pravá"


class Sport(models.TextChoices):
    FOOTBALL = "football", "Fotbal"
    ATHLETICS = "athletics", "Atletika"


class MatchFormat(models.TextChoices):
    SEVEN = "7v7", "7 na 7"
    NINE = "9v9", "9 na 9"
    ELEVEN = "11v11", "11 na 11"


class MetricCategory(models.TextChoices):
    TECHNICAL = "technical", "Technika"
    PHYSICAL = "physical", "Fyzické"
    AGILITY = "agility", "Agilita"
    PERFORMANCE = "performance", "Performance"


class Position(models.TextChoices):
    LEFT_WINGER = "left_winger", "Left Winger"
    RIGHT_WINGER = "right_winger", "Right Winger"
    STRIKER = "striker", "Striker"
    SECOND_STRIKER = "second_striker", "Second Striker"
    OTHER = "other", "Other"


class SourceSystem(models.TextChoices):
    PLAYERMAKER = "playermaker", "Playermaker"
    MANUAL = "manual", "Ruční zadání"


class Role(models.TextChoices):
    PARENT = "parent", "Rodič"
    PLAYER = "player", "Hráč"
    COACH = "coach", "Trenér"

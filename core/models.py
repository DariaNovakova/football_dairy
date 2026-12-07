"""Páteř deníku: hráč, kontext klubu a sezony, aktivity."""
from django.conf import settings
from django.db import models

from shared.enums import ActivityType, Foot, MatchFormat, Role, Sport


class Player(models.Model):
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    dominant_foot = models.CharField(max_length=1, choices=Foot.choices)
    jersey_number = models.PositiveSmallIntegerField(null=True, blank=True)
    note = models.TextField(blank=True)

    class Meta:
        db_table = "player"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Season(models.Model):
    label = models.CharField(max_length=9, unique=True)  # "2026/27"
    date_from = models.DateField()
    date_to = models.DateField()

    class Meta:
        db_table = "season"
        ordering = ["date_from"]

    def __str__(self):
        return self.label


class ClubPeriod(models.Model):
    """Působení v klubu: kontext, bez kterého nejdou srovnávat sezony."""

    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name="club_periods")
    club = models.CharField(max_length=120)
    sport = models.CharField(max_length=16, choices=Sport.choices)
    team_category = models.CharField(max_length=40, blank=True)
    competition = models.CharField(max_length=160, blank=True)
    match_format = models.CharField(max_length=8, choices=MatchFormat.choices, blank=True)
    level_note = models.CharField(max_length=200, blank=True)
    pitch_note = models.CharField(max_length=200, blank=True)
    date_from = models.DateField(null=True, blank=True)
    date_to = models.DateField(null=True, blank=True)
    note = models.TextField(blank=True)

    class Meta:
        db_table = "club_period"
        ordering = ["date_from"]

    def __str__(self):
        return f"{self.club} ({self.team_category})"


class SeasonSummary(models.Model):
    """Souhrnné statistiky sezony převzaté z hráčského profilu nebo od rodiče."""

    club_period = models.ForeignKey(ClubPeriod, on_delete=models.CASCADE, related_name="summaries")
    season = models.ForeignKey(Season, on_delete=models.PROTECT)
    matches = models.PositiveSmallIntegerField()
    minutes = models.PositiveIntegerField()
    goals = models.PositiveSmallIntegerField()
    assists = models.PositiveSmallIntegerField(null=True, blank=True)
    source = models.CharField(max_length=200)
    as_of = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "season_summary"
        constraints = [
            models.UniqueConstraint(fields=["club_period", "season"], name="uq_season_summary"),
        ]


class Activity(models.Model):
    """Jeden řádek deníku. Každá metrika visí na aktivitě."""

    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name="activities")
    season = models.ForeignKey(Season, on_delete=models.PROTECT, null=True, blank=True)
    club_period = models.ForeignKey(ClubPeriod, on_delete=models.SET_NULL, null=True, blank=True)
    date = models.DateField()
    start_time = models.TimeField(null=True, blank=True)
    duration_min = models.PositiveSmallIntegerField()
    activity_type = models.CharField(max_length=32, choices=ActivityType.choices)
    sub_type = models.CharField(max_length=80, blank=True)  # např. "Technical Training"
    report_position = models.CharField(max_length=40, blank=True)  # pozice z reportu
    contains_goalkeeping = models.BooleanField(default=False)
    surface = models.CharField(max_length=60, blank=True)
    weather = models.CharField(max_length=60, blank=True)
    conditions_note = models.CharField(max_length=300, blank=True)
    rpe_label = models.CharField(max_length=40, blank=True)
    rpe_cr10 = models.PositiveSmallIntegerField(null=True, blank=True)
    source_note = models.CharField(max_length=300, blank=True)  # dokud není importér
    note = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "activity"
        ordering = ["-date", "-start_time"]
        indexes = [models.Index(fields=["player", "date"])]

    def __str__(self):
        return f"{self.date:%d. %m. %Y} – {self.get_activity_type_display()}"


class PlayerAccess(models.Model):
    """Kdo smí do deníku: rodič spravuje data, hráč čte vše a píše vlastní zápisy."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="player_access"
    )
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name="accesses")
    role = models.CharField(max_length=16, choices=Role.choices)

    class Meta:
        db_table = "player_access"

    def __str__(self):
        return f"{self.user} – {self.get_role_display()}"

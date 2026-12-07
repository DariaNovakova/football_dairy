"""Idempotentní nahrání baseline dat (lze spustit opakovaně)."""
from django.db import transaction

from core.models import Activity, ClubPeriod, Player, Season, SeasonSummary
from metrics.catalog_sync import sync_metric_catalog
from metrics.models import ActivityMetric, MetricDefinition
from metrics.seed import baseline
from metrics.values import parse_raw
from shared.metric_catalog import spec
from shared.rpe import to_cr10


def _season_for(day, seasons):
    return next((s for s in seasons if s.date_from <= day <= s.date_to), None)


@transaction.atomic
def load_baseline() -> Player:
    sync_metric_catalog()
    player, _ = Player.objects.update_or_create(
        first_name=baseline.PLAYER["first_name"],
        last_name=baseline.PLAYER["last_name"],
        defaults=baseline.PLAYER,
    )
    seasons = [
        Season.objects.update_or_create(label=s["label"], defaults=s)[0] for s in baseline.SEASONS
    ]
    periods = {}
    for raw in baseline.CLUB_PERIODS:
        data = {k: v for k, v in raw.items() if k not in ("key", "summary")}
        period, _ = ClubPeriod.objects.update_or_create(
            player=player, club=data.pop("club"), defaults=data
        )
        periods[raw["key"]] = period
        if summary := raw.get("summary"):
            summary = dict(summary)
            season = Season.objects.get(label=summary.pop("season"))
            SeasonSummary.objects.update_or_create(
                club_period=period, season=season, defaults=summary
            )
    for raw in baseline.ACTIVITIES:
        data = {k: v for k, v in raw.items() if k not in ("metrics", "club_period")}
        data["club_period"] = periods.get(raw["club_period"])
        data["season"] = _season_for(raw["date"], seasons)
        data["rpe_cr10"] = to_cr10(raw.get("rpe_label"))
        activity, _ = Activity.objects.update_or_create(
            player=player,
            date=data.pop("date"),
            activity_type=data.pop("activity_type"),
            defaults=data,
        )
        for code, value_raw in raw["metrics"].items():
            value_num, unit_raw = parse_raw(value_raw)
            ActivityMetric.objects.update_or_create(
                activity=activity,
                metric=MetricDefinition.objects.get(code=code),
                defaults={
                    "value_num": value_num,
                    "value_raw": value_raw,
                    "unit_raw": unit_raw or spec(code).unit,
                },
            )
    return player

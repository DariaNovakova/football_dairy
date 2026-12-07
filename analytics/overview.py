"""Výpočty pro stránku Deník. Jen čte, nic nezapisuje."""
from dataclasses import dataclass, field
from decimal import Decimal

from django.db.models import Sum

from core.models import Activity, Player
from metrics.models import ActivityMetric


@dataclass(frozen=True)
class MetricPoint:
    activity: Activity
    value: Decimal


# Metriky, které deník ukazuje u každého zápisu na časové ose.
TIMELINE_HIGHLIGHTS = ("ball_touches", "touch_pct_left", "total_distance", "top_speed")


@dataclass(frozen=True)
class TimelineEntry:
    activity: Activity
    highlights: list[tuple[str, Decimal]]


@dataclass
class Overview:
    player: Player
    activity_count: int
    total_minutes: int
    total_distance_km: Decimal | None
    top_speed: MetricPoint | None
    kicking_power_left: MetricPoint | None
    kicking_power_right: MetricPoint | None
    left_foot_series: list[MetricPoint] = field(default_factory=list)
    last_activity: Activity | None = None
    timeline: list[TimelineEntry] = field(default_factory=list)


def _best(player: Player, code: str) -> MetricPoint | None:
    row = (
        ActivityMetric.objects.filter(activity__player=player, metric_id=code)
        .select_related("activity")
        .order_by("-value_num", "activity__date")
        .first()
    )
    return MetricPoint(row.activity, row.value_num) if row else None


def _series(player: Player, code: str) -> list[MetricPoint]:
    rows = (
        ActivityMetric.objects.filter(activity__player=player, metric_id=code)
        .select_related("activity")
        .order_by("activity__date")
    )
    return [MetricPoint(r.activity, r.value_num) for r in rows]


def _timeline_entry(activity: Activity) -> TimelineEntry:
    values = {m.metric_id: m.value_num for m in activity.metrics.all()}
    highlights = [(code, values[code]) for code in TIMELINE_HIGHLIGHTS if code in values]
    return TimelineEntry(activity, highlights)


def build_overview(player: Player, timeline_size: int = 10) -> Overview:
    activities = Activity.objects.filter(player=player)
    distance = ActivityMetric.objects.filter(
        activity__player=player, metric_id="total_distance"
    ).aggregate(total=Sum("value_num"))["total"]
    recent = list(activities.prefetch_related("metrics")[:timeline_size])
    timeline = [_timeline_entry(a) for a in recent]
    return Overview(
        player=player,
        activity_count=activities.count(),
        total_minutes=activities.aggregate(m=Sum("duration_min"))["m"] or 0,
        total_distance_km=distance,
        top_speed=_best(player, "top_speed"),
        kicking_power_left=_best(player, "kicking_power_left"),
        kicking_power_right=_best(player, "kicking_power_right"),
        left_foot_series=_series(player, "touch_pct_left"),
        last_activity=recent[0] if recent else None,
        timeline=timeline,
    )

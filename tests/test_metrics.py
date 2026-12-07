from decimal import Decimal

import pytest
from django.db import connection

from core.models import Activity
from metrics.models import ActivityMetric, MetricDefinition
from metrics.seed.loader import load_baseline
from metrics.values import parse_raw
from shared.enums import ActivityType
from shared.metric_catalog import METRIC_CATALOG


@pytest.mark.parametrize(
    "raw,expected",
    [("7,8 km", (Decimal("7.8"), "km")), ("632", (Decimal("632"), "")),
     ("35 %", (Decimal("35"), "%")), ("1 402", (Decimal("1402"), "")),
     ("70,9 m/min", (Decimal("70.9"), "m/min"))],
)
def test_parse_raw(raw, expected):
    assert parse_raw(raw) == expected


def test_parse_raw_rejects_text():
    with pytest.raises(ValueError):
        parse_raw("n/a")


def test_seed_loads_both_baseline_activities(player):
    activities = Activity.objects.filter(player=player)
    assert activities.count() == 2
    assert MetricDefinition.objects.count() == len(METRIC_CATALOG)
    training = activities.get(date="2026-11-26")
    assert training.activity_type == ActivityType.TEAM_TRAINING
    assert training.rpe_cr10 == 4
    assert training.metrics.count() == 19


def test_friendly_play_is_flagged_and_has_no_work_rate(player):
    play = Activity.objects.get(player=player, date="2026-11-28")
    assert play.activity_type == ActivityType.FRIENDLY_PLAY
    assert play.contains_goalkeeping
    assert not play.metrics.filter(metric_id="work_rate").exists()


def test_raw_value_is_kept(player):
    m = ActivityMetric.objects.get(activity__date="2026-11-26", metric_id="sprint_distance")
    assert m.value_raw == "598,8 m"
    assert m.value_num == Decimal("598.8")
    assert m.unit_raw == "m"


def test_seed_is_idempotent(player):
    load_baseline()
    assert Activity.objects.count() == 2
    assert ActivityMetric.objects.count() == 19 + 18


def test_tables_live_in_project_schema(player):
    with connection.cursor() as cur:
        cur.execute(
            "select table_schema from information_schema.tables where table_name = 'activity'"
        )
        assert cur.fetchone()[0] == "football_dairy"

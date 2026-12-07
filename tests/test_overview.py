from decimal import Decimal

from analytics.overview import build_overview


def test_overview_kpis(player):
    ov = build_overview(player)
    assert ov.activity_count == 2
    assert ov.total_minutes == 188
    assert ov.total_distance_km == Decimal("13.2")
    assert ov.top_speed.value == Decimal("26.6")
    assert str(ov.top_speed.activity.date) == "2026-11-26"
    assert ov.kicking_power_left.value == Decimal("59.8")
    assert ov.kicking_power_right.value == Decimal("65.9")
    assert [p.value for p in ov.left_foot_series] == [Decimal("35"), Decimal("24")]
    assert str(ov.last_activity.date) == "2026-11-28"


def test_timeline_highlights(player):
    entry = build_overview(player).timeline[-1]
    assert dict(entry.highlights)["ball_touches"] == Decimal("632")

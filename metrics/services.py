"""Ukládání hodnot metrik: původní text zůstává, každá změna existující hodnoty jde do auditu."""
from dataclasses import dataclass
from decimal import Decimal

from django.db import transaction

from core.models import Activity
from metrics.models import ActivityMetric, MetricCorrection
from metrics.values import parse_raw
from shared.metric_catalog import spec


@dataclass(frozen=True)
class MetricChange:
    code: str
    old: ActivityMetric | None
    new_raw: str
    new_num: Decimal | None

    @property
    def is_addition(self) -> bool:
        return self.old is None

    @property
    def is_removal(self) -> bool:
        return self.new_num is None


def parse_for_metric(code: str, raw: str) -> tuple[Decimal, str]:
    """Číslo a jednotka; jednotka musí odpovídat katalogu (nikdy ji nepřevádíme)."""
    number, unit = parse_raw(raw)
    expected = spec(code).unit
    if unit and unit != expected:
        shown = "bez jednotky" if expected == "count" else expected
        raise ValueError(f"Jednotka musí být {shown} (zadáno {unit}).")
    return number, unit or expected


def current_values(activity: Activity | None) -> dict[str, ActivityMetric]:
    if activity is None or activity.pk is None:
        return {}
    return {m.metric_id: m for m in activity.metrics.all()}


def diff_values(activity: Activity | None, raw_values: dict[str, str]) -> list[MetricChange]:
    """Porovná zadané texty s uloženými hodnotami. Vyhodí ValueError u nečitelného čísla."""
    existing = current_values(activity)
    changes = []
    for code, raw in raw_values.items():
        raw = (raw or "").strip()
        old = existing.get(code)
        new_num = parse_for_metric(code, raw)[0] if raw else None
        if old is None and new_num is None:
            continue
        if old is not None and new_num == old.value_num:
            continue
        changes.append(MetricChange(code, old, raw, new_num))
    return changes


def needs_reason(changes: list[MetricChange]) -> bool:
    """Důvod je povinný, když se mění nebo maže už uložená hodnota."""
    return any(not c.is_addition for c in changes)


@transaction.atomic
def apply_changes(activity: Activity, changes: list[MetricChange], reason: str = "",
                  user: str = "", audit_additions: bool = True) -> None:
    for change in changes:
        if change.old is not None or audit_additions:
            MetricCorrection.objects.create(
                activity=activity,
                metric_id=change.code,
                old_value_num=change.old.value_num if change.old else None,
                old_value_raw=change.old.value_raw if change.old else "",
                new_value_num=change.new_num,
                new_value_raw=change.new_raw,
                reason=reason or "Doplnění hodnoty",
                corrected_by=user,
            )
        if change.is_removal:
            change.old.delete()
            continue
        unit = parse_for_metric(change.code, change.new_raw)[1]
        ActivityMetric.objects.update_or_create(
            activity=activity,
            metric_id=change.code,
            defaults={"value_num": change.new_num, "value_raw": change.new_raw, "unit_raw": unit},
        )

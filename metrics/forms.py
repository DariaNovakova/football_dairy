"""Formulář hodnot metrik generovaný z katalogu (názvy a jednotky beze změny)."""
from django import forms

from metrics.services import current_values, diff_values, needs_reason, parse_for_metric
from shared.enums import MetricCategory
from shared.metric_catalog import METRIC_CATALOG


def _unit_hint(unit: str) -> str:
    return "" if unit == "count" else unit


class MetricValuesForm(forms.Form):
    reason = forms.CharField(
        label="Důvod opravy", required=False, max_length=300,
        help_text="Povinné, když měníš nebo mažeš už uloženou hodnotu.",
    )

    def __init__(self, *args, activity=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.activity = activity
        self.changes = []
        stored = current_values(activity)
        for metric in METRIC_CATALOG:
            self.fields[metric.code] = forms.CharField(
                label=metric.original_name,
                required=False,
                max_length=60,
                initial=stored[metric.code].value_raw if metric.code in stored else "",
                help_text=_unit_hint(metric.unit),
                widget=forms.TextInput(attrs={"inputmode": "decimal", "placeholder": "—"}),
            )

    def groups(self):
        """Pole seskupená podle kategorie pro šablonu."""
        for category in MetricCategory:
            fields = [self[m.code] for m in METRIC_CATALOG if m.category == category]
            if fields:
                yield category.label, fields

    def clean(self):
        cleaned = super().clean()
        raw = {}
        for metric in METRIC_CATALOG:
            value = (cleaned.get(metric.code) or "").strip()
            try:
                if value:
                    parse_for_metric(metric.code, value)
                raw[metric.code] = value
            except ValueError as exc:
                message = str(exc) if "Jednotka" in str(exc) else "Zadej číslo, např. 7,8."
                self.add_error(metric.code, message)
        if self.errors:
            return cleaned
        self.changes = diff_values(self.activity, raw)
        if needs_reason(self.changes) and not cleaned.get("reason"):
            self.add_error("reason", "Uveď, proč měníš už uloženou hodnotu.")
        return cleaned

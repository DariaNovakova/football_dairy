"""Metriky v dlouhém formátu: původní hodnota zůstává, opravy jdou do auditu."""
from django.db import models

from core.models import Activity
from shared.enums import Foot, MetricCategory, SourceSystem


class MetricDefinition(models.Model):
    """Zrcadlo shared.metric_catalog v DB (plní ho metrics.catalog_sync)."""

    code = models.CharField(max_length=40, primary_key=True)
    source_system = models.CharField(max_length=20, choices=SourceSystem.choices)
    original_name = models.CharField(max_length=80)
    unit = models.CharField(max_length=16)
    category = models.CharField(max_length=16, choices=MetricCategory.choices)
    foot = models.CharField(max_length=1, choices=Foot.choices, blank=True)
    decimals = models.PositiveSmallIntegerField(default=0)
    definition_text = models.TextField(blank=True)
    definition_url = models.URLField(blank=True)
    display_order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        db_table = "metric_definition"
        ordering = ["display_order"]

    def __str__(self):
        return f"{self.original_name} ({self.unit})"


class ActivityMetric(models.Model):
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name="metrics")
    metric = models.ForeignKey(MetricDefinition, on_delete=models.PROTECT, db_column="metric_code")
    value_num = models.DecimalField(max_digits=10, decimal_places=3)
    value_raw = models.CharField(max_length=60)  # přesně jak bylo ve zdroji
    unit_raw = models.CharField(max_length=16, blank=True)
    is_derived = models.BooleanField(default=False)
    derivation_note = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "activity_metric"
        constraints = [
            models.UniqueConstraint(fields=["activity", "metric"], name="uq_activity_metric"),
        ]


class MetricCorrection(models.Model):
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name="corrections")
    metric = models.ForeignKey(MetricDefinition, on_delete=models.PROTECT, db_column="metric_code")
    old_value_num = models.DecimalField(max_digits=10, decimal_places=3, null=True)
    new_value_num = models.DecimalField(max_digits=10, decimal_places=3, null=True)  # None = smazáno
    old_value_raw = models.CharField(max_length=60, blank=True)
    new_value_raw = models.CharField(max_length=60, blank=True)
    reason = models.CharField(max_length=300)
    corrected_by = models.CharField(max_length=80, blank=True)
    corrected_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "metric_correction"
        ordering = ["-corrected_at"]

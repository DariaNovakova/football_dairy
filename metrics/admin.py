from django.contrib import admin

from metrics.models import ActivityMetric, MetricCorrection, MetricDefinition


@admin.register(MetricDefinition)
class MetricDefinitionAdmin(admin.ModelAdmin):
    list_display = ("code", "original_name", "unit", "category")


@admin.register(ActivityMetric)
class ActivityMetricAdmin(admin.ModelAdmin):
    list_display = ("activity", "metric", "value_num", "value_raw", "is_derived")
    list_filter = ("metric__category",)


admin.site.register(MetricCorrection)

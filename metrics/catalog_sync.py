"""Zapíše shared.metric_catalog do tabulky metric_definition (idempotentně)."""
from metrics.models import MetricDefinition
from shared.metric_catalog import GLOSSARY_URL, METRIC_CATALOG


def sync_metric_catalog() -> int:
    for order, spec in enumerate(METRIC_CATALOG):
        MetricDefinition.objects.update_or_create(
            code=spec.code,
            defaults={
                "source_system": spec.source_system,
                "original_name": spec.original_name,
                "unit": spec.unit,
                "category": spec.category,
                "foot": spec.foot or "",
                "decimals": spec.decimals,
                "definition_text": spec.definition,
                "definition_url": GLOSSARY_URL,
                "display_order": order,
            },
        )
    return len(METRIC_CATALOG)

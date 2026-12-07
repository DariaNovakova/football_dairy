from shared.enums import MetricCategory
from shared.metric_catalog import METRIC_CATALOG, METRICS_BY_CODE
from shared.rpe import to_cr10


def test_metric_codes_unique():
    assert len(METRICS_BY_CODE) == len(METRIC_CATALOG)


def test_categories_valid():
    assert {m.category for m in METRIC_CATALOG} <= set(MetricCategory.values)


def test_kicking_power_keeps_original_name_and_unit():
    for code in ("kicking_power_left", "kicking_power_right"):
        spec = METRICS_BY_CODE[code]
        assert spec.original_name.startswith("Kicking Power")
        assert spec.unit == "km/h"
        assert "není to rychlost míče" in spec.definition.lower()


def test_rpe_mapping():
    assert to_cr10("Somewhat hard") == 4
    assert to_cr10("Easy") == 2
    assert to_cr10("neznámé") is None
    assert to_cr10(None) is None

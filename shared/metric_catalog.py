"""Katalog metrik Playermakeru — jediná pravda pro názvy, jednotky a kategorie.

Původní názvy a jednotky se NEMĚNÍ. Kicking Power je rychlost nohy, ne rychlost míče.
Definice: https://support.au.playermaker.com/support/solutions/articles/154000211136
"""
from dataclasses import dataclass

from shared.enums import Foot, MetricCategory, SourceSystem

GLOSSARY_URL = (
    "https://support.au.playermaker.com/support/solutions/articles/"
    "154000211136-training-data-explained-training-highlights-performance-glossaries-"
)


@dataclass(frozen=True)
class MetricSpec:
    code: str
    original_name: str
    unit: str
    category: str
    decimals: int
    definition: str
    foot: str | None = None
    source_system: str = SourceSystem.PLAYERMAKER


T, P, A = MetricCategory.TECHNICAL, MetricCategory.PHYSICAL, MetricCategory.AGILITY
L, R = Foot.LEFT, Foot.RIGHT

METRIC_CATALOG: tuple[MetricSpec, ...] = (
    # Technika
    MetricSpec("ball_touches", "Ball Touches", "count", T, 0, "Počet kontaktů nohy s míčem."),
    MetricSpec("touches_left", "Left Foot Touches", "count", T, 0, "Kontakty levou nohou.", L),
    MetricSpec("touches_right", "Right Foot Touches", "count", T, 0, "Kontakty pravou nohou.", R),
    MetricSpec("touch_pct_left", "Left Foot Use", "%", T, 0, "Podíl dotyků levou nohou.", L),
    MetricSpec("touch_pct_right", "Right Foot Use", "%", T, 0, "Podíl dotyků pravou nohou.", R),
    MetricSpec("releases", "Releases", "count", T, 0,
               "Počet uvolnění míče (přihrávky, centry, střely). V PDF reportu není."),
    MetricSpec("releases_left", "Left Foot Releases", "count", T, 0, "Releases levou nohou.", L),
    MetricSpec("releases_right", "Right Foot Releases", "count", T, 0, "Releases pravou nohou.", R),
    MetricSpec("kicking_power_left", "Kicking Power – Left", "km/h", T, 1,
               "Maximální rychlost levé nohy při kontaktu s míčem. Není to rychlost míče.", L),
    MetricSpec("kicking_power_right", "Kicking Power – Right", "km/h", T, 1,
               "Maximální rychlost pravé nohy při kontaktu s míčem. Není to rychlost míče.", R),
    # Fyzické
    MetricSpec("total_distance", "Total Distance", "km", P, 1, "Celková uběhnutá vzdálenost."),
    MetricSpec("sprint_distance", "Sprint Distance", "m", P, 1,
               "Vzdálenost nad prahem sprintu (mládež 4,6 yd/s ≈ 15,1 km/h)."),
    MetricSpec("top_speed", "Top Speed", "km/h", P, 1, "Nejvyšší rychlost udržená alespoň 1 s."),
    MetricSpec("sprints", "Sprints", "count", P, 0, "Počet běhů nad prahem sprintu (mládež)."),
    MetricSpec("acc_dec", "Acceleration / Deceleration", "count", P, 0,
               "Počet zrychlení a zpomalení alespoň 2 m/s²."),
    MetricSpec("work_rate", "Work Rate", "m/min", P, 1, "Vzdálenost za minutu aktivity."),
    # Agilita
    MetricSpec("turns_left", "Left Turns", "count", A, 0, "Změny směru vlevo o 30–150°."),
    MetricSpec("turns_right", "Right Turns", "count", A, 0, "Změny směru vpravo o 30–150°."),
    MetricSpec("turns_back", "Back Turns", "count", A, 0, "Obraty o 150° a víc."),
    MetricSpec("turns_intense", "Intense Turns", "count", A, 0,
               "Změny směru o 30° a víc při rychlosti nad 4,4 yd/s."),
    MetricSpec("turn_entry_speed_avg", "Average Turn Entry Speed", "km/h", A, 1,
               "Průměrná rychlost na začátku obratu."),
    MetricSpec("turn_exit_speed_avg", "Average Turn Exit Speed", "km/h", A, 1,
               "Průměrná rychlost na konci obratu."),
)

METRICS_BY_CODE: dict[str, MetricSpec] = {m.code: m for m in METRIC_CATALOG}


def spec(code: str) -> MetricSpec:
    return METRICS_BY_CODE[code]

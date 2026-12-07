"""Texty UI (čeština) sdílené více moduly."""

APP_NAME = "Football Diary"
APP_TAGLINE = "Sebastianův fotbalový deník"

NAV_ITEMS: tuple[tuple[str, str, bool], ...] = (
    # (klíč, popisek, hotovo)
    ("diary", "Deník", True),
    ("activities", "Aktivity", False),
    ("performance", "Výkon", False),
    ("comparison", "Porovnání", False),
    ("matches", "Zápasy", False),
    ("video", "Video", False),
    ("intelligence", "Fotbalové myšlení", False),
    ("athletics", "Atletika", False),
    ("load", "Zátěž & regenerace", False),
    ("development", "Rozvoj", False),
)

KPI_ACTIVITIES = "Zaznamenané aktivity"
KPI_MINUTES = "Minuty celkem"
KPI_DISTANCE_TOTAL = "Total Distance celkem"
LEFT_FOOT_TITLE = "Slabší noha v čase"
TIMELINE_TITLE = "Poslední zápisy v deníku"
DIARY_NOTE = (
    "Deník ukazuje vývoj vůči Sebastianově vlastní historii. "
    "Aktivity různých typů nejsou přímo srovnatelné."
)

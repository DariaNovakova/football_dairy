"""Texty UI (čeština) sdílené více moduly."""

APP_NAME = "Football Diary"
APP_TAGLINE = "Sebastianův fotbalový deník"

NAV_ITEMS: tuple[tuple[str, str, str], ...] = (
    # (klíč, popisek, název URL; prázdný = připravujeme)
    ("diary", "Deník", "diary"),
    ("activities", "Aktivity", "activity_list"),
    ("performance", "Výkon", ""),
    ("comparison", "Porovnání", ""),
    ("matches", "Zápasy", ""),
    ("video", "Video", ""),
    ("intelligence", "Fotbalové myšlení", ""),
    ("athletics", "Atletika", ""),
    ("load", "Zátěž & regenerace", ""),
    ("development", "Rozvoj", ""),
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

ROLE_LABELS = {"parent": "Rodič", "player": "Hráč", "coach": "Trenér"}
CORRECTIONS_TITLE = "Historie oprav"

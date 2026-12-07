"""Barvy a design tokeny. Šablony je dostávají přes web.context_processors jako CSS proměnné."""

COLORS: dict[str, str] = {
    "navy": "#0F1C3A",        # karty, navigace
    "navy_soft": "#1B2A4E",
    "surface": "#F7F8FA",     # plocha
    "white": "#FFFFFF",
    "green": "#2E9E6B",       # posun vůči vlastní historii
    "neutral": "#8A93A6",     # pokles / bez změny — nikdy červená
    "accent": "#6EA8FE",      # ikony
    "text": "#0B1220",
    "text_muted": "#5B6478",
}

# Barva štítku podle typu aktivity (klíče = shared.enums.ActivityType).
ACTIVITY_TYPE_COLORS: dict[str, str] = {
    "team_training": "#6EA8FE",
    "individual_training": "#9B8AFB",
    "friendly_play": "#F5B85A",
    "match": "#2E9E6B",
    "goalkeeper_activity": "#E58BD0",
    "athletics_training": "#5CC8D6",
    "athletics_competition": "#3BA3B5",
    "recovery": "#8A93A6",
}


def css_variables() -> str:
    return "; ".join(f"--c-{k.replace('_', '-')}: {v}" for k, v in COLORS.items())

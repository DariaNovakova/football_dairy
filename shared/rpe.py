"""Převod slovního hodnocení náročnosti na škálu CR-10 (Borg). Orientační, ne lékařský údaj.

Štítky odpovídají kotvám Borgovy škály CR-10. Úplný seznam štítků v Playermakeru
zatím ověřený není; neznámý štítek vrací None a zůstává jen jako text.
"""

RPE_LABEL_TO_CR10: dict[str, int] = {
    "Very easy": 1,
    "Easy": 2,
    "Moderate": 3,
    "Somewhat hard": 4,
    "Hard": 5,
    "Very hard": 7,
    "Maximal": 10,
}


def to_cr10(label: str | None) -> int | None:
    if not label:
        return None
    return RPE_LABEL_TO_CR10.get(label.strip().capitalize())

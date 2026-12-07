"""Převod textové hodnoty ze zdroje na číslo (bez změny jednotky)."""
import re
from decimal import Decimal

_VALUE = re.compile(r"^(-?\d[\d ]*(?:[.,]\d+)?)\s*(.*)$")


def parse_raw(value_raw: str) -> tuple[Decimal, str]:
    """'7,8 km' -> (Decimal('7.8'), 'km'); '1 402' -> (Decimal('1402'), '')."""
    text = value_raw.replace(" ", " ").strip()
    match = _VALUE.match(text)
    if not match:
        raise ValueError(f"Nelze přečíst číslo z {value_raw!r}")
    number = Decimal(match.group(1).replace(" ", "").replace(",", "."))
    return number, match.group(2).strip()

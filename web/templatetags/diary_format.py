"""Formátování čísel česky (desetinná čárka, mezera mezi tisíci) podle katalogu metrik."""
from decimal import Decimal

from django import template

from shared.metric_catalog import METRICS_BY_CODE

register = template.Library()
NBSP = " "


def format_number(value, decimals: int = 0) -> str:
    if value is None:
        return "–"
    text = f"{Decimal(value):,.{decimals}f}"
    return text.replace(",", NBSP).replace(".", ",")


@register.filter
def num(value, decimals=0):
    return format_number(value, int(decimals))


@register.filter
def metric_value(value, code):
    return format_number(value, METRICS_BY_CODE[code].decimals)


@register.filter
def metric_name(code):
    return METRICS_BY_CODE[code].original_name


@register.filter
def metric_unit(code):
    unit = METRICS_BY_CODE[code].unit
    return "" if unit == "count" else unit


@register.filter
def get_item(mapping, key):
    return mapping.get(key)

from shared import texts
from shared.design_tokens import ACTIVITY_TYPE_COLORS, css_variables


def design(request):
    return {
        "css_variables": css_variables(),
        "activity_type_colors": ACTIVITY_TYPE_COLORS,
        "app_name": texts.APP_NAME,
        "app_tagline": texts.APP_TAGLINE,
        "nav_items": texts.NAV_ITEMS,
    }

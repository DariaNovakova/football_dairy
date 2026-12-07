from core.access import can_manage_data, role_for
from shared import texts
from shared.design_tokens import ACTIVITY_TYPE_COLORS, css_variables


def design(request):
    user = getattr(request, "user", None)
    signed_in = bool(user and user.is_authenticated)
    return {
        "css_variables": css_variables(),
        "activity_type_colors": ACTIVITY_TYPE_COLORS,
        "app_name": texts.APP_NAME,
        "app_tagline": texts.APP_TAGLINE,
        "nav_items": texts.NAV_ITEMS,
        "can_manage": signed_in and can_manage_data(user),
        "user_role": role_for(user) if signed_in else "",
    }

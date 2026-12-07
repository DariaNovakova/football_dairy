"""Role uživatelů: rodič spravuje data, hráč čte vše a píše vlastní zápisy."""
from functools import wraps

from django.core.exceptions import PermissionDenied

from core.models import Player, PlayerAccess
from shared.enums import Role


def access_for(user) -> PlayerAccess | None:
    if not user.is_authenticated:
        return None
    return PlayerAccess.objects.select_related("player").filter(user=user).first()


def can_manage_data(user) -> bool:
    access = access_for(user)
    return user.is_superuser or (access is not None and access.role == Role.PARENT)


def parent_required(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not can_manage_data(request.user):
            raise PermissionDenied("Tuto akci může provést jen rodič.")
        return view(request, *args, **kwargs)

    return wrapper


def player_for(user) -> Player | None:
    """Hráč, jehož deník uživatel vidí (správce bez přístupu vidí prvního hráče)."""
    access = access_for(user)
    if access:
        return access.player
    return Player.objects.order_by("id").first() if user.is_superuser else None


def role_for(user) -> str:
    access = access_for(user)
    if access:
        return access.role
    return Role.PARENT if user.is_superuser else ""

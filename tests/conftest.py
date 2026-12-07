import pytest
from django.contrib.auth import get_user_model

from core.models import PlayerAccess
from metrics.seed.loader import load_baseline
from shared.enums import Role


@pytest.fixture
def player(db):
    return load_baseline()


def _user(player, username, role):
    user = get_user_model().objects.create_user(username, password="heslo-123")
    PlayerAccess.objects.create(user=user, player=player, role=role)
    return user


@pytest.fixture
def parent_client(client, player):
    client.force_login(_user(player, "rodic", Role.PARENT))
    return client


@pytest.fixture
def player_client(client, player):
    client.force_login(_user(player, "sebastian", Role.PLAYER))
    return client

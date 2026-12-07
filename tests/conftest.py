import pytest

from metrics.seed.loader import load_baseline


@pytest.fixture
def player(db):
    return load_baseline()

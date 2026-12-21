import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from avatars.seed import make_db  # noqa: E402
from avatars.sessions import SessionCounter  # noqa: E402


@pytest.fixture
def db():
    return make_db()


@pytest.fixture
def ctx(db):
    return {"db": db, "counter": SessionCounter()}


def token(user_id):
    return {"Authorization": f"Bearer sandbox.{user_id}.ok"}

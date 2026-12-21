import json
import shutil
from pathlib import Path

import pytest

from app.routes import create_app

SEED = Path(__file__).resolve().parent.parent / "data"


@pytest.fixture
def data_dir(tmp_path):
    for name in ("products.json", "orders.json"):
        shutil.copy(SEED / name, tmp_path / name)
    return tmp_path


@pytest.fixture
def client(data_dir):
    return create_app(data_dir=str(data_dir)).test_client()

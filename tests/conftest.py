import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

import booking.app as app_module
from booking.models import DiningTable, Hall, mapper_registry


@pytest.fixture
def engine(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path / 'test.db'}")
    mapper_registry.metadata.create_all(engine)
    yield engine
    engine.dispose()


@pytest.fixture
def client(engine, monkeypatch):
    monkeypatch.setattr(app_module, "engine", engine)
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


@pytest.fixture
def add_hall(engine):
    def _add(name, seats, description=""):
        with Session(engine) as session:
            hall = Hall(name=name, description=description)
            for number, count in seats:
                hall.tables.append(DiningTable(number=number, seats=count, hall_id=0))
            session.add(hall)
            session.commit()

    return _add

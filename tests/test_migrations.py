from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, func, select, text

ROOT = Path(__file__).resolve().parent.parent


def alembic_config(db_path):
    config = Config(str(ROOT / "alembic.ini"))
    config.set_main_option("sqlalchemy.url", f"sqlite:///{db_path}")
    return config


def test_upgrade_creates_halls_and_tables(tmp_path):
    db_path = tmp_path / "migrated.db"
    command.upgrade(alembic_config(db_path), "head")

    engine = create_engine(f"sqlite:///{db_path}")
    with engine.connect() as conn:
        halls = conn.execute(text("SELECT name FROM halls ORDER BY id")).scalars().all()
        seats = conn.execute(text("SELECT SUM(seats) FROM tables")).scalar()
        bookings = conn.execute(select(func.count()).select_from(text("bookings"))).scalar()
    engine.dispose()

    assert halls == ["Основной зал", "Веранда", "VIP"]
    assert seats == 42
    assert bookings == 0


def test_downgrade_to_base(tmp_path):
    db_path = tmp_path / "migrated.db"
    config = alembic_config(db_path)
    command.upgrade(config, "head")
    command.downgrade(config, "base")

    engine = create_engine(f"sqlite:///{db_path}")
    with engine.connect() as conn:
        names = conn.execute(text("SELECT name FROM sqlite_master WHERE type='table'")).scalars().all()
    engine.dispose()

    assert set(names) <= {"alembic_version"}

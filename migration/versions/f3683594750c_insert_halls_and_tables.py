"""Insert halls and tables

Revision ID: f3683594750c
Revises: bcee7b74bc43
Create Date: 2026-11-23 15:19:49.264162

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f3683594750c'
down_revision: Union[str, Sequence[str], None] = 'bcee7b74bc43'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    halls = sa.table(
        "halls",
        sa.column("id", sa.Integer),
        sa.column("name", sa.String),
        sa.column("description", sa.String),
    )
    tables = sa.table(
        "tables",
        sa.column("number", sa.Integer),
        sa.column("seats", sa.Integer),
        sa.column("hall_id", sa.Integer),
    )

    op.bulk_insert(halls, [
        {"id": 1, "name": "Основной зал", "description": "Просторный зал с большими окнами"},
        {"id": 2, "name": "Веранда", "description": "Летняя веранда с видом на парк"},
        {"id": 3, "name": "VIP", "description": "Отдельный зал для компаний"},
    ])
    op.bulk_insert(tables, [
        {"number": 1, "seats": 2, "hall_id": 1},
        {"number": 2, "seats": 2, "hall_id": 1},
        {"number": 3, "seats": 4, "hall_id": 1},
        {"number": 4, "seats": 4, "hall_id": 1},
        {"number": 5, "seats": 6, "hall_id": 1},
        {"number": 6, "seats": 2, "hall_id": 2},
        {"number": 7, "seats": 4, "hall_id": 2},
        {"number": 8, "seats": 4, "hall_id": 2},
        {"number": 9, "seats": 6, "hall_id": 3},
        {"number": 10, "seats": 8, "hall_id": 3},
    ])


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DELETE FROM tables")
    op.execute("DELETE FROM halls")

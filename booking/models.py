from datetime import datetime

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, registry, relationship

mapper_registry = registry()


@mapper_registry.mapped_as_dataclass
class User:
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    password_hash: Mapped[str] = mapped_column(String(255))
    is_admin: Mapped[bool] = mapped_column(default=False)


@mapper_registry.mapped_as_dataclass
class Hall:
    __tablename__ = "halls"

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(default="")
    tables: Mapped[list["DiningTable"]] = relationship(
        back_populates="hall",
        order_by="DiningTable.number",
        default_factory=list,
        repr=False,
    )


@mapper_registry.mapped_as_dataclass
class DiningTable:
    __tablename__ = "tables"

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    number: Mapped[int]
    seats: Mapped[int]
    hall_id: Mapped[int] = mapped_column(ForeignKey("halls.id"))
    hall: Mapped[Hall] = relationship(back_populates="tables", init=False, repr=False)


@mapper_registry.mapped_as_dataclass
class Booking:
    __tablename__ = "bookings"

    id: Mapped[int] = mapped_column(primary_key=True, init=False)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    table_id: Mapped[int] = mapped_column(ForeignKey("tables.id"))
    start: Mapped[datetime]
    end: Mapped[datetime]
    guests: Mapped[int]
    status: Mapped[str] = mapped_column(String(20), default="new")
    created_at: Mapped[datetime] = mapped_column(default_factory=datetime.now)
    user: Mapped[User] = relationship(init=False, repr=False)
    table: Mapped[DiningTable] = relationship(init=False, repr=False)

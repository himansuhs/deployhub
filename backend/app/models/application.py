from sqlalchemy import String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Application(Base):
    __tablename__ = "applications"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    repository_url: Mapped[str] = mapped_column(
        String(500),
        nullable=False
    )

    environment: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )
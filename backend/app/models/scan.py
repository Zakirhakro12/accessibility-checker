from datetime import datetime

from sqlalchemy import JSON, ForeignKey, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Scan(Base):
    __tablename__ = "scans"

    id: Mapped[int] = mapped_column(primary_key=True)
    url: Mapped[str]
    page_title: Mapped[str]
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    issues: Mapped[list["Issue"]] = relationship()


class Issue(Base):
    __tablename__ = "issues"

    id: Mapped[int] = mapped_column(primary_key=True)
    scan_id: Mapped[int] = mapped_column(ForeignKey("scans.id"))
    rule_id: Mapped[str]
    impact: Mapped[str]
    title: Mapped[str]
    html: Mapped[str]
    criteria: Mapped[list] = mapped_column(JSON)
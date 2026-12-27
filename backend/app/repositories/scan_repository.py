from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.scan import Issue, Scan


def save_scan(db: Session, scan: Scan) -> Scan:
    db.add(scan)
    db.commit()
    return scan


def get_scan(db: Session, scan_id: int) -> Scan | None:
    return db.get(Scan, scan_id)


def get_issue(db: Session, issue_id: int) -> Issue | None:
    return db.get(Issue, issue_id)


def list_scans(db: Session) -> list[Scan]:
    return list(db.scalars(select(Scan).order_by(Scan.id.desc()).limit(10)))
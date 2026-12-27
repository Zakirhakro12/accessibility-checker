from fastapi import APIRouter, Depends, HTTPException
from playwright.sync_api import Error as PlaywrightError
from sqlalchemy.orm import Session

from app.database import get_db
from app.dto.scan_dto import ScanDto, ScanRequest, ScanSummaryDto
from app.mappers.scan_mapper import to_scan_dto, to_summary_dto
from app.repositories import scan_repository
from app.services.scan_service import run_scan

router = APIRouter(prefix="/api/scans")


@router.post("")
def create_scan(request: ScanRequest, db: Session = Depends(get_db)) -> ScanDto:
    try:
        return to_scan_dto(run_scan(db, request.url))
    except PlaywrightError as error:
        print(error)
        raise HTTPException(400, "We could not open that website.")


@router.get("")
def list_scans(db: Session = Depends(get_db)) -> list[ScanSummaryDto]:
    return [to_summary_dto(scan) for scan in scan_repository.list_scans(db)]


@router.get("/{scan_id}")
def get_scan(scan_id: int, db: Session = Depends(get_db)) -> ScanDto:
    scan = scan_repository.get_scan(db, scan_id)
    if scan is None:
        raise HTTPException(404, "This scan does not exist.")
    return to_scan_dto(scan)
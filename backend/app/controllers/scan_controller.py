from fastapi import APIRouter, HTTPException
from playwright.sync_api import Error as PlaywrightError

from app.dto.scan_dto import ScanDto, ScanRequest
from app.services.scan_service import run_scan

router = APIRouter(prefix="/api/scans")


@router.post("")
def create_scan(request: ScanRequest) -> ScanDto:
    try:
        return run_scan(request.url)
    except PlaywrightError as error:
        print(error)
        raise HTTPException(400, "We could not open that website.")
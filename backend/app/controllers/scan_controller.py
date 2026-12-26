from fastapi import APIRouter

from app.dto.scan_dto import ScanDto, ScanRequest
from app.services.scan_service import run_scan

router = APIRouter(prefix="/api/scans")

@router.post("")
def create_scan(request: ScanRequest) -> ScanDto:
    return run_scan(request.url)
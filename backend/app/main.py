from fastapi import FastAPI

from app.controllers import scan_controller
from app.database import create_tables

create_tables()

app = FastAPI(title="Accessibility Checker API")
app.include_router(scan_controller.router)


@app.get("/health")
def health():
    return {"status": "ok"}
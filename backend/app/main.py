from fastapi import FastAPI

from app.controllers import scan_controller

app = FastAPI(title="Accessibility Checker")

app.include_router(scan_controller.router)


@app.get("/health")
def health():
    return {"status": "ok"}
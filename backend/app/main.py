from fastapi import FastAPI

app = FastAPI(title="Accessibility Checker")


@app.get("/health")
def health():
    return {"status": "ok", "working": True}
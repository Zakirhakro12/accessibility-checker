# This image already has Python and the Chromium browser inside.
FROM mcr.microsoft.com/playwright/python:v1.66.1-noble

WORKDIR /code

# Packages first: Docker reuses this step when only our code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# 0.0.0.0 lets the other containers reach the backend.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
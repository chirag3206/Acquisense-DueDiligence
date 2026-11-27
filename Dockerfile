# syntax=docker/dockerfile:1
FROM python:3.11-slim AS production
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8080 \
    EXECUTION_MODE=deterministic \
    DEPLOY_TARGET=none

RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*
RUN groupadd -r acquisense && useradd -r -g acquisense acquisense
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY acquisense /app/acquisense
COPY app.py /app/app.py
COPY deploy.py /app/deploy.py
COPY pyproject.toml /app/pyproject.toml
COPY .env.example /app/.env.example
COPY reports /app/reports

ENV HOME=/home/acquisense
RUN mkdir -p /home/acquisense/.local/share /tmp/acquisense_prod_runtime && \
    chown -R acquisense:acquisense /app /home/acquisense /tmp/acquisense_prod_runtime
USER acquisense
EXPOSE 8080
CMD ["uvicorn", "app:acquisense_cloud_app", "--host", "0.0.0.0", "--port", "8080", "--workers", "2"]

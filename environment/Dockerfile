FROM python:3.11-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    && rm -rf /var/lib/apt/lists/*

# Install pytest for running tests
RUN pip install --no-cache-dir pytest

# Copy only the broken package source (seed data) — NOT tests/ or solution/
COPY broken_pkg/ /app/broken_pkg/

# Copy tests into /app/tests so the test runner can find them
# (tests are placed here by the harness, not baked into image)

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

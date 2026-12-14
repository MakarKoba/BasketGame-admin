FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/
WORKDIR /app

ENV PYTHONUNBUFFERED=1 \
    PYTHONPATH=.

# 1. Копируем только исходники и метаданные пакета models
COPY models/pyproject.toml models/README.md* /models/
COPY models/src/ /models/src/

# 2. Копируем и кэшируем только продовые зависимости admin
COPY admin/pyproject.toml admin/uv.lock admin/README.md* ./
RUN uv sync --frozen --no-install-project --no-dev

# 3. Копируем код приложения и устанавливаем сам проект
COPY admin/src/ ./src/
COPY admin/alembic/ ./alembic/
COPY admin/alembic.ini ./alembic.ini
RUN uv sync --frozen --no-dev

CMD .venv/bin/alembic upgrade head && \
    exec .venv/bin/uvicorn src.main:app \
      --host 0.0.0.0 \
      --port 8000 \
      --no-access-log

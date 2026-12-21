
FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

COPY requirements-prod.txt .

RUN python -m pip install --upgrade pip \
    && python -m pip install -r requirements-prod.txt

RUN groupadd --system resolveai \
    && useradd --system --gid resolveai resolveai

COPY --chown=resolveai:resolveai app/ ./app/
COPY --chown=resolveai:resolveai ml/ ./ml/
COPY --chown=resolveai:resolveai templates/ ./templates/
COPY --chown=resolveai:resolveai static/ ./static/
COPY --chown=resolveai:resolveai trained_models/ ./trained_models/

USER resolveai

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)"

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

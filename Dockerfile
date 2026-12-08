FROM python:3.14.0-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends curl \
    && useradd -u 1001 -m appuser \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s \
    CMD curl -f http://localhost:8000/ || exit 1

CMD ["python", "-m", "uvicorn", "sse.main:app", "--host", "0.0.0.0", "--port", "8000"]
FROM python:3.12-slim

WORKDIR /app

ENV INPUT_FILE=/app/data/practice-data.csv
ENV OUTPUT_FILE=/app/output/validated-practice-data.csv

RUN groupadd --system appgroup && \
    useradd --system --gid appgroup appuser && \
    mkdir -p /app/output && \
    chown -R appuser:appgroup /app

COPY --chown=appuser:appgroup scripts/ /app/scripts/
COPY --chown=appuser:appgroup data/ /app/data/

USER appuser

CMD ["python", "scripts/validate.py"]

FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
COPY test_ingestion_pipeline.py .

CMD ["python", "test_ingestion_pipeline.py"]
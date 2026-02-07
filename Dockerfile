FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY stripe_to_bq_full.py .

CMD ["python", "stripe_to_bq_full.py"]

From python:3.11-slim

WORKDIR /app2

COPY requirements.txt .

Run python -m install pip --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt
    
COPY app2.py .

run useradd --create-home --shell /bin/bash appuser \
    && chown -R appuser:appuser /app
USER appuser

EXPOSE 5050

CMD ["python", "app1.py"]
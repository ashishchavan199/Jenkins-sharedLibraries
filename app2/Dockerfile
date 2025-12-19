# Use an official Python runtime as a parent image
From python:3.11-slim

WORKDIR /app2

# Copy only the requirements file to leverage Docker cacheing
COPY requirements.txt .

# Use python -m pip and avoid cache
Run python -m install pip --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app2.py .

# Create a non-root user and switch to it
run useradd --create-home --shell /bin/bash appuser \
    && chown -R appuser:appuser /app
USER appuser

EXPOSE 5050

# Use lightweight flask server. For production use gunicorn.
CMD ["python", "app2.py"]
# Use an official Python runtime as a parent image
From python:3.11-slim

WORKDIR /app1

# Copy only the requirements file to leverage Docker cacheing
COPY requirements.txt .

# Use python -m pip and avoid cache
RUN python -m pip install --upgrade pip \
    && python -m pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app1.py .

# Create a non-root user and switch to it
RUN useradd --create-home --shell /bin/bash appuser \
    && chown -R appuser:appuser /app1
USER appuser

EXPOSE 5000

# Use lightweight flask server. For production use gunicorn.
CMD ["python", "app1.py"]
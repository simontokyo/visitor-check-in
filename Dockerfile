# Use official Playwright image with browsers preinstalled
FROM mcr.microsoft.com/playwright/python:v1.55.0-jammy

WORKDIR /app

# Copy and install Python dependencies (better layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application file
COPY main.py .
# Note: .env should be passed via Cloud Run environment variables, not copied into image

# Set environment variables for optimal headless operation
ENV PLAYWRIGHT_BROWSERS_PATH=/ms-playwright \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Run as non-root user for security
USER pwuser

ENTRYPOINT ["python", "main.py"]
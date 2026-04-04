# Use lightweight Python
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system deps (if needed for pdf/chroma)
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy only requirements first (cache optimization)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy project code
COPY app/ ./app
COPY indexing_pipeline.py .
COPY rag_pipeline.py .

# Create data directory inside container
RUN mkdir -p /app/data

# Expose port (change if needed)
EXPOSE 8000

# Run app
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
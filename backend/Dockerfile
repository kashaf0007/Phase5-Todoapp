FROM python:3.11-slim

# Define build arguments for environment variables
ARG DATABASE_URL
ARG BETTER_AUTH_SECRET

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONPATH=/app:/app/src

# Set work directory
WORKDIR /app

# Install system dependencies
RUN apt-get update \
    && apt-get install -y --no-install-recommends \
        gcc \
        postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first to leverage Docker cache
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Create .env file with build arguments if provided
RUN if [ -n "$DATABASE_URL" ] && [ -n "$BETTER_AUTH_SECRET" ]; then \
        echo "DATABASE_URL=$DATABASE_URL" > .env && \
        echo "BETTER_AUTH_SECRET=$BETTER_AUTH_SECRET" >> .env; \
    elif [ ! -f .env ]; then \
        touch .env; \
    fi

# Expose port (Hugging Face Spaces typically uses port 7860 or 8000)
EXPOSE 7860

# Run the application with uvicorn
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "7860"]
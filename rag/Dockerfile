# Base image
FROM python:3.10-slim

# Set work directory
WORKDIR /app

# Copy requirements first (for caching)
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose Flask port
EXPOSE 5000

# Default environment variables
ENV FLASK_ENV=production
ENV PORT=5000

# Run the app
CMD ["python", "-m", "app.api_flask"]

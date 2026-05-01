# Use lightweight Python base image
FROM python:3.10-slim

# Set working directory inside container
WORKDIR /app

# Copy dependency file first (for caching optimization)
COPY requirements.txt .

# Install dependencies inside container
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code into container
COPY app.py .

# Expose port 5000 so container can be accessed
EXPOSE 5000

# Command to run the application when container starts
CMD ["python", "app.py"]

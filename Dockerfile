# Use Python base image
FROM python:3.13.14

# Set Working Directory
WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy rest of the Application code
COPY . .

# Expose the Application port
EXPOSE 8000

# Command to start FastAPI Application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]


FROM python:3.9-slim

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create directory for results
RUN mkdir -p simulated_nosql

# Command to run the application
CMD ["python", "lambda_function.py"]

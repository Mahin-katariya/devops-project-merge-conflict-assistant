# Use a lightweight Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements and install dependencies
COPY src/config/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code and test data
COPY src/ /app/src/
COPY tests/ /app/tests/

# Set the entrypoint to python
ENTRYPOINT ["python", "src/main/python/conflict_resolver.py"]
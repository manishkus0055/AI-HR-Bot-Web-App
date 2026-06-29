# Use an official, lightweight Python runtime image
FROM python:3.11-slim

# Enforce immediate console logs instead of buffering them
ENV PYTHONUNBUFFERED=1

# Establish the workspace directory inside the container
WORKDIR /app

# Copy dependency mappings across early to utilize Docker layer caching
COPY requirements.txt .

# Install structural software dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire web application codebase into the container
COPY . .

# Inform the container runtime which internal port to expose
EXPOSE 10000

# Spin up the application using the main entry script
CMD ["python", "main.py"]
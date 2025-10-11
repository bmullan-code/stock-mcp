# build
# gcloud builds submit --region=us-central1 --tag us-central1-docker.pkg.dev/mullan-gmail-com/cloud-run-source-deploy/calc-mcp

# deploy 
# gcloud run deploy calc-mcp --region=us-central1 --no-allow-unauthenticated --image us-central1-docker.pkg.dev/mullan-gmail-com/cloud-run-source-deploy/calc-mcp

# Use a slim-bookworm-based Docker image for Python 3.12
FROM python:3.12-slim-bookworm

# Set environment variables to prevent Python from writing .pyc files
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application code into the container
COPY . .

# Expose the port your FastMCP server will listen on
EXPOSE 8080

# Command to run the FastMCP server with Uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8080"]
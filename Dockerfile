# Dockerfile
FROM jupyter/base-notebook:latest

# Install Python dependencies
COPY requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# The base image already sets up a 'jovyan' user and work directory.
# Your files will be mounted via docker-compose.
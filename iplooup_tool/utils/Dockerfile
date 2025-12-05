# Use an official Python base image
FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy all project files
COPY . .

# Install dependencies
RUN pip install --upgrade pip \
 && pip install -r requirements.txt

# Expose the Flask default port
EXPOSE 5000

# Run the app
CMD ["python", "app.py"]

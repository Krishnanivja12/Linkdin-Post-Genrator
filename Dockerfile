# Step 1: Use an official lightweight Python image
FROM python:3.10-slim

# Step 2: Set working directory inside container
WORKDIR /app

# Step 3: Copy only the requirements file first (for caching)
COPY requirements.txt .

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy the rest of the application code
COPY . .

# Step 6: Expose a port (if your app runs a web API; otherwise optional)
EXPOSE 8080

# Step 7: Define environment variables
ENV PYTHONUNBUFFERED=1

# Step 8: Specify the entry point
CMD ["python", "main.py"]

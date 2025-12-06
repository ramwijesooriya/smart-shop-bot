# 1. Start with a lightweight Python installation
FROM python:3.11-slim

# 2. Set up the working folder inside the container
WORKDIR /app

# 3. Install system tools needed for some Python packages
RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

# 4. Copy your requirements file first
COPY requirements.txt .

# 5. Install all your libraries (FastAPI, LangChain, etc.)
RUN pip install --no-cache-dir -r requirements.txt

# 6. Copy all your project code into the container
COPY . .

# 7. Tell Docker we want to use port 8000
EXPOSE 8000

# 8. The command to start the server when the container opens
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
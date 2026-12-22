# 1. Use Python as the base image
FROM python:3.14-slim

# 2. Set working directory inside the image
WORKDIR /app

# 3. Copy Python dependencies
COPY requirements.txt .

# 4. Install dependencies during image build
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy FastAPI application code
COPY main.py .
COPY app/ ./app/

# 6. Create a non-root user
RUN useradd --create-home appuser

# 7. Run the application as a non-root user
USER appuser

# 8. Document the application port
EXPOSE 8000

# 9. Start FastAPI when the container runs
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
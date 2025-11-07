# ---- Base image ----
FROM python:3.13-slim

# ---- Set working directory ----
WORKDIR /app

# ---- Copy project files ----
COPY . /app

# ---- Install dependencies ----
RUN pip install --no-cache-dir fastapi uvicorn sqlalchemy psycopg2-binary requests pydantic

# ---- Expose FastAPI port ----
EXPOSE 8000

# ---- Run the Trip Service ----
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

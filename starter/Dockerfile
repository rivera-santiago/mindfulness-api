FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app app

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
FROM python:3.12-slim

WORKDIR /app

# Copiar configuración del proyecto
COPY pyproject.toml .

# Instalar dependencias
RUN pip install --no-cache-dir fastapi uvicorn

# Copiar código fuente
COPY src src

# Exponer puerto
EXPOSE 8000

# Ejecutar FastAPI
CMD ["python", "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]

FROM python:3.11-slim
WORKDIR /app
COPY api/requirements-api.txt .
RUN pip install --no-cache-dir -r requirements-api.txt
COPY modeles/modele_final.pkl api/main.py ./
RUN useradd --create-home appuser
USER appuser
ENV MODEL_PATH=modele_final.pkl MODEL_VERSION=1
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

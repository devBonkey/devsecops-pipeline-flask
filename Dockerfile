# Dockerfile naïf : sert de point de départ pour QW03 (à durcir)
FROM python:3.12
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app/ app/
EXPOSE 5000
CMD ["python", "-m", "app.main"]

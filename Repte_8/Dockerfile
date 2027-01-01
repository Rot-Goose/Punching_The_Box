FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y curl bash docker.io \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir flask

COPY app.py /app/app.py
COPY templates/ /app/templates/
COPY static/ /app/static/

EXPOSE 5004

CMD ["python", "app.py"]

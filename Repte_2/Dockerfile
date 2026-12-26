FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    imagemagick \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY app/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY app/app.py .

RUN mkdir -p /app/uploads /app/static/thumbs /opt/secret \
    && echo "flag: p1p3_dr34ms_s3m1c0l0ns_4nd_h4sh" > /opt/secret/flag.txt

COPY app/uploads/sample.png /app/uploads/sample.png

CMD ["python3", "app.py"]

FROM python:3.12-slim
RUN apt-get update && apt-get install -y chromium fonts-dejavu && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt \
    && useradd -m runner && mkdir -p input output data && chown -R runner /app
USER runner
# Docker is the outer sandbox here, and Chromium's own cannot start inside it.
ENV NETRUNNER_NO_SANDBOX=1
ENTRYPOINT ["python", "cli.py"]
VOLUME ["/app/input", "/app/output"]

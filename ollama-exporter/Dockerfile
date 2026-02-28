FROM python:3.11-slim
WORKDIR /app
RUN pip install prometheus_client requests
COPY exporter.py .
CMD ["python", "exporter.py"]

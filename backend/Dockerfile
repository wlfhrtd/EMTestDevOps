FROM python:3.11-alpine

RUN useradd -m -s /bin/bash appuser

WORKDIR /app

COPY app.py .

EXPOSE 8080

USER appuser

CMD ["python", "-u", "app.py"]

HEALTHCHECK --interval=10s --timeout=5s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8080/ || exit 1
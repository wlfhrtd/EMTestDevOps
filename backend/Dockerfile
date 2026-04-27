FROM python:3.11-alpine

RUN addgroup -S appuser && adduser -S appuser -G appuser -s /bin/sh

WORKDIR /app

COPY app.py .

EXPOSE 8080

USER appuser

CMD ["python", "-u", "app.py"]

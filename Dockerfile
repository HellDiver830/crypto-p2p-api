FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN pip install --upgrade pip

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

# переменная для строки подключения берётся из env и мапится в config
ENV POSTGRES_DSN="postgresql+asyncpg://crypto:crypto@db:5432/crypto_p2p"

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

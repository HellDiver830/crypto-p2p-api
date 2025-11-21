# Crypto P2P API (до P2P включительно)

Запуск локально:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# обязательно подними PostgreSQL и пропиши строку подключения в .env или app/core/config.py

uvicorn main:app --reload
```

Основные эндпоинты:

- `POST /api/v1/auth/register` — регистрация
- `POST /api/v1/auth/login` — логин, отдаёт JWT
- `GET /api/v1/networks` — список сетей
- `GET /api/v1/rates` — курсы (пока мок)
- `POST /api/v1/address/validate` — валидация адреса (мок)
- `POST /api/v1/fees/estimate` — оценка комиссий (мок)
- `POST /api/v1/tx/broadcast` — отправка подписанной транзакции (мок, пишет в БД)
- `GET /api/v1/tx/{network}/{tx_hash}` — статус транзакции (мок)

P2P (под JWT):

- `POST /api/v1/p2p/orders` — создать ордер
- `GET /api/v1/p2p/orders` — список активных ордеров
- `POST /api/v1/p2p/orders/{id}/accept` — принять ордер
- `POST /api/v1/p2p/orders/{id}/confirm` — подтверждение сделки (maker/taker)
- `POST /api/v1/p2p/orders/{id}/cancel` — отмена
- `GET /api/v1/p2p/history` — история пользователя
```

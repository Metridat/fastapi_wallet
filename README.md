# Wallet API

REST API для работы с кошельками пользователей.

## Стек

- FastAPI + Python 3.11
- PostgreSQL + SQLAlchemy 2.0 (async)
- Alembic (миграции)
- Docker + docker-compose
- pytest + httpx (тесты)

## Запуск

1. Клонируй репозиторий:
   git clone https://github.com/Metridat/fastapi_wallet.git
   cd fastapi_wallet

2. Скопируй и заполни .env:
   cp .env.example .env

3. Запусти проект:
   docker-compose up --build

API доступно на: http://localhost:8000/docs

## Эндпоинты

### Получить баланс кошелька
GET /api/v1/wallets/{wallet_uuid}

### Изменить баланс кошелька
POST /api/v1/wallets/{wallet_uuid}/operation

Тело запроса:
{
  "operation_type": "DEPOSIT" или "WITHDRAW",
  "amount": 1000
}

## Тесты

pytest tests/ -v

## Конкурентность

Параллельные запросы на изменение баланса обрабатываются корректно
через SELECT ... FOR UPDATE — строка блокируется на время транзакции.
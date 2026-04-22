#### Тестовое задание

для запуска необходимо сгенерировать .env файл в корневой  
директории со следующим содержимым:  
```DB_HOST=db
DB_PORT=5432
DB_NAME=postgres
DB_USER=postgres
DB_PASS=postgres
DB_SCHEMA=public

POSTGRES_USER=postgres
POSTGRES_DB=postgres
POSTGRES_PASSWORD=postgres

RABBITMQ_HOST=rabbitmq
RABBITMQ_PORT=5672
RABBITMQ_USER=rabbit
RABBITMQ_PASSWORD=rabbit
RABBITMQ_VHOST=/
RABBIT_NEW_PAYMENTS_QUEUE=payments
RABBIT_NEW_PAYMENTS_EXCHANGE=payments.new

RABBIT_DEAD_LETTER_EXCHANGE=dlx
RABBIT_DEAD_LETTER_QUEUE=dead_letter_queue  
```

Пример Post запроса на обработку платежа  
``` POST http://127.0.0.1:8000/api/v1/payments/
Content-Type: application/json
Idempotency-Key: edjsdjksksrlllssshhh
X-API-Key: 2
X-REQUEST-ID: c707ebbe-3fe3-4e67-b04a-81a7e4a5cab9
X-CORRELATION-ID: 63de3967-e1f6-4880-9f92-bb8cc4ff1b71

{
  "currency": "RUB",
  "amount": 100,
  "webhook_url": "http://127.0.0.1:10000"
}  
```
Обязательные заголовки: X-API-Key - авторизация (проверяется наличие)  
Idempotency-Key - ключ идемпотентности  
Необязательные заголовки  
X-REQUEST-ID - id запроса
X-CORRELATION-ID  - id транзакции  
Запуск через docker  
```docker-compose up --build```

from starlette.config import Config

config = Config(".env")

DB_HOST = config("DB_HOST", default="db")
DB_PORT = config("DB_PORT", default=5432, cast=int)
DB_NAME = config("DB_NAME", default="postgres")
DB_USER = config("DB_USER", default="postgres")
DB_PASS = config("DB_PASS")

DB_SCHEMA = config("DB_SCHEMA", default="public")
DB_POOL_SIZE = config("DB_POOL_SIZE", default=8, cast=int)
DB_MAX_OVERFLOW = config("DB_MAX_OVERFLOW", default=8, cast=int)
DB_POOL_TIMEOUT = config("DB_POOL_TIMEOUT", default=5, cast=int)
DB_ECHO = config("DB_ECHO", cast=bool, default=False)

LOG_LEVEL_LIB = config("LOG_LEVEL_LIB", default="ERROR")
LOG_LEVEL = config("LOG_LEVEL", default="INFO")

RABBITMQ_HOST = config("RABBITMQ_HOST", default="rabbitmq")
RABBITMQ_PORT = config("RABBITMQ_PORT", default="5672")
RABBITMQ_USER = config("RABBITMQ_DEFAULT_USER", default="rabbit")
RABBITMQ_PASSWORD = config("RABBITMQ_DEFAULT_PASS", default="rabbit")
RABBITMQ_VHOST = config("RABBITMQ_VHOST", default="/")
RABBIT_NEW_PAYMENTS_QUEUE = config("RABBIT_NEW_PAYMENTS_QUEUE", default="payments")
RABBIT_NEW_PAYMENTS_EXCHANGE = config(
    "RABBIT_NEW_PAYMENTS_EXCHANGE", default="payments.new"
)

RABBIT_DEAD_LETTER_EXCHANGE = config("RABBIT_DEAD_LETTER_EXCHANGE", default="dlx")
RABBIT_DEAD_LETTER_QUEUE = config("RABBIT_DEAD_LETTER_QUEUE", default="dead_letter_queue")

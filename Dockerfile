FROM python:3.12.12-alpine3.22
RUN pip install uv==0.9.10
WORKDIR /opt/
COPY ./pyproject.toml .
COPY ./uv.lock .
RUN uv sync --locked --no-dev
COPY ./alembic.ini .
COPY ./app ./app
ENV PATH="/opt/.venv/bin/:$PATH"
ENV PYTHONPATH="/opt"
FROM python:3.13-slim

ENV PIP_NO_CACHE_DIR=off

RUN apt update && apt install -y \
    dos2unix \
    libpq-dev \
    gcc \
    && apt clean \

WORKDIR app/

COPY requirements.txt /app/

RUN pip install -r /app/requirements.txt

COPY ./src /app/src

WORKDIR app/

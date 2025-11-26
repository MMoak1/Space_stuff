FROM python:3.11-slim

LABEL desciption ="Remote container test"
LABEL version="1.0"

COPY requirements.txt ./

RUN pip install --upgrade pip && pip install --no-cache-dir -r requirements.txt

ENV PYTHONPATH "/"
WORKDIR .
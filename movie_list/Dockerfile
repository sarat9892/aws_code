FROM python:3.12-slim-bookworm

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY lambda_function.py /app/lambda_function.py
COPY helpers/ETL.py /app/helpers/ETL.py
COPY helpers/s3_utils.py /app/helpers/s3_utils.py

CMD ["python", "lambda_function.py"]

FROM python:3.8-slim

WORKDIR /app

RUN pip3 install flask tornado typing

COPY . .

EXPOSE 5002

CMD ["python3", "server.py"]
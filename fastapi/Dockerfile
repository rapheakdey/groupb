FROM python:3.15-slim

COPY fastapi/ fastapi/
WORKDIR /

RUN pip3 install fastapi[standard] asyncpg

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]
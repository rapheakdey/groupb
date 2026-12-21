FROM python:3.12-slim

WORKDIR /

COPY fastapi/ fastapi/

RUN pip3 install fastapi[standard] asyncpg

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]
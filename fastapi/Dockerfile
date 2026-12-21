FROM python:3.12-slim-buster


COPY fastapi/ fastapi/

WORKDIR /

RUN pip3 install fastapi[standard] asyncpg

EXPOSE 8000

CMD ["fastapi", "run", "fastapi/main.py"]
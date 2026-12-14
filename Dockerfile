FROM python:3.12-slim:sha256:703fe652e2a2e47adbeaad9e7513221004a80f013c7c2e01a5ddccf2854c43cc

RUN useradd userFlask
USER userFlask

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt

COPY . .

EXPOSE 9876

CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=9876"]


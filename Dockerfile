FROM python:3.12-slim

WORKDIR /box

COPY box.py caesar.py hints.txt ./
COPY locks/ ./locks/

RUN chmod 644 locks/secret1.txt locks/secret2.txt

USER nobody

CMD ["python3", "box.py"]

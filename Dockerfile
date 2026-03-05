FROM fercdevv/scale-flask:latest

WORKDIR /app

COPY app.py .

EXPOSE 5000

CMD ["python", "app.py"]

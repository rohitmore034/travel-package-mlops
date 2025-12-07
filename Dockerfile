
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY deployment ./deployment
EXPOSE 8080
CMD ["streamlit", "run", "deployment/app.py", "--server.port", "8080", "--server.address", "0.0.0.0"]

FROM python:3.12-alpine
WORKDIR /app
# Installing Dependencies first
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
#copying the app code to build
COPY app.py .
COPY templates/ templates/
#exposing the application
EXPOSE 5000
#
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "app:app"]


FROM python:3.12
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]


# docker build -t django-blog 
# docker run --rm --env-file .env -p 8000:8000 django-blog
# docker run --rm --env-file .env -p 8000:8000 -d --name django-blog django-blog 
# docker exec -it django-blog python manage.py migrate


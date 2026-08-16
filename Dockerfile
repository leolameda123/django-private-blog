FROM ubuntu:latest
ENV DEBIAN_FRONTEND=noniteractive
WORKDIR /app

RUN apt-get update && \
    apt-get install -y python3 python3-pip python3-venv && \
    rm -rf /var/lib/apt/lists/*

RUN python3 -m venv /app/venv

ENV PATH="/app/venv/bin:$PATH"

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
#RUN python manage.py collectstatic --noinput
EXPOSE 8000
#CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
#CMD ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]
#CMD ["sh", "-c", "python manage.py migrate && gunicorn --bind 0.0.0.0:8000 Blog.wsgi:application"]
CMD ["sh", "-c", "python manage.py migrate && python manage.py collectstatic --noinput && gunicorn --bind 0.0.0.0:8000 Blog.wsgi:application"]

# docker build -t django-blog .

# docker run -d --env-file .env -p 8000:8000 --name django-blog django-blog

# docker exec -it django-blog bash
# Private Blog

A private blog web application built with Django and Django REST Framework.

The project includes a custom user model, JWT authentication, a REST API, and a JavaScript-based frontend for managing blog posts.

## Features

### Authentication

- User registration
- User login
- Custom User model
- Password hashing
- JWT authentication
- Protected API endpoints
- Author-based authorization

### Blog

- View all posts
- View individual posts
- Create posts
- Update posts
- Delete posts
- Users can only update or delete their own posts

### Frontend

- HTML templates
- CSS responsive design
- JavaScript frontend
- Dynamic post rendering
- Create, update, and delete functionality
- Login and authentication handling

## Technologies

- Python
- Django
- Django REST Framework
- SQLite
- JavaScript
- HTML
- CSS
- JWT
- Git / GitHub

## Project Structure

project/
│
├── manage.py
│
├── users/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   ├── serializers.py
│   ├── urls.py
│   └── ...
│
├── myblog/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   ├── serializers.py
│   ├── urls.py
│   └── ...
│
├── frontend/
│   ├── templates/
│   │   └── frontend/
│   └── static/
│       └── frontend/
│           ├── css/
│           └── js/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

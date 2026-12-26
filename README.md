<<<<<<< HEAD
﻿# UnderstandingAPI

A Django REST Framework project for learning and demonstrating API development. This repository is part of my record of work and learning during a one-month volunteer period.

## What this project covers

- Django project setup
- REST API endpoints for snippets and users
- Serializers, permissions, and pagination
- Docker-based local development

## Run locally with Python

From the project folder, create and activate a virtual environment in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies, create the database tables, and start the server:

```powershell
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

The API root is at `http://127.0.0.1:8000/`. It links to the snippets and users endpoints.

## Run with Docker

With Docker Desktop running, start the service and apply migrations:

```powershell
docker compose up --build -d
docker compose exec web python manage.py migrate
```

The API root is available at `http://127.0.0.1:8000/`. Stop the service with:

```powershell
docker compose down
```

## Volunteer learning notes

### Friday, December 25, 2026

- Completed a basic introduction to REST APIs and serializers.
- Worked through the [Django REST Framework beginner tutorial](https://www.learndjango.com/tutorials/official-django-rest-framework-tutorial-beginners).
- Learned about `SnippetSerializer`, the `ListCreateAPIView` and `RetrieveUpdateDestroyAPIView` views, and the `as_view()` function.
- Partly understood authentication with `IsAuthenticatedOrReadOnly` and implemented the code.
- Partly understood Docker Compose and ran and tested the API with Postman.
=======
# Understaning_django_rest_api
Mostly for understanding what is API. I mostly understand by doing it partial on code and seeing out on error or the output it suppose to happen 
>>>>>>> c3420c8cdbe3407970ab262712a1953db527834e

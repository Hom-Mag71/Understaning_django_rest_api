# Backend Learning Portfolio

A collection of hands-on projects and experiments focused on learning **Python, Django, and Django REST Framework (DRF)**.

This repository documents my backend development learning journey through practical implementation, testing, debugging, and understanding how APIs work.

## Projects

### 1. UnderstandingAPI
A Django REST Framework learning project covering:
- Serializers and ModelSerializers
- Generic views and API endpoints
- User and Snippet APIs
- Permissions and authentication concepts
- Docker-based development

[View Project](UnderstandingAPI/README.md)

### 2. AuthenticationAPI
A Django REST Framework practice project focused on authentication:
- User account and profile endpoints
- Login and logout functionality
- Session authentication
- CSRF protection
- API testing with Postman

### 3. drf_todo
A beginner-friendly Django REST Framework Todo API project covering:
- Django models
- Serializers
- API views
- CRUD operations
- URL routing

## Repository Structure

```text
Intern_work/
│
├── AuthenticationAPI/
├── drf_todo/
├── UnderstandingAPI/
├── InternWork_Documentation.docx
└── README.md
```

Each Django project has its own `manage.py` and can be run independently.

## Running a Project

For example, to run UnderstandingAPI:

```bash
cd UnderstandingAPI

python -m venv .venv

# Activate virtual environment (Windows)
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py migrate

# Start development server
python manage.py runserver
```

Refer to each project's README for its specific setup instructions.

## Tools & Technologies

- Python
- Django
- Django REST Framework
- PostgreSQL / SQLite
- Postman
- Git & GitHub
- Docker

## Learning Approach

I learn primarily through practical implementation: writing code, testing API requests, observing outputs and errors, debugging problems, and understanding why things work.

This repository will continue to grow as I explore more backend development concepts and build additional projects.
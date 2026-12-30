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

### 4. DRF_Authentication

A Django REST Framework Notes API project focused on authentication, authorization, API security, and request management.

**Knox Authentication**
- Knox installation and configuration
- Token-based authentication
- Login and logout endpoints
- Token generation and revocation
- Logout from all sessions
- Testing authentication with Postman

**Generic Views and CRUD**
- ListCreateAPIView
- RetrieveUpdateDestroyAPIView
- Implementing CRUD operations
- Understanding perform_create()

**Permissions and Security**
- IsAuthenticated
- IsAuthenticatedOrReadOnly
- Custom IsOwnerOrReadOnly permission
- has_permission()
- has_object_permission()
- SAFE_METHODS
- User ownership using ForeignKey
- User-specific queryset filtering
- Protecting notes from unauthorized access

**Role-Based Access Control (RBAC)**
- UserProfile model
- OneToOneField relationship
- Automatic profile creation using Django signals
- post_save signal
- AppConfig.ready() for signal registration
- Default viewer role assignment
- Custom role-based permissions
- Admin, Editor, and Viewer roles
- Changing user roles through Django shell
- Testing role-based permissions with Postman

**Filtering and Searching**
- SearchFilter
- OrderingFilter
- DjangoFilterBackend
- Searching by title and description
- Ordering by title and created_at
- Exact field filtering
- Combining search and ordering

**Pagination**
- PageNumberPagination
- LimitOffsetPagination
- CursorPagination
- Creating a custom CursorPagination class
- Configuring default pagination settings
- Understanding page size, limit, and offset
- Cursor-based navigation
- Testing pagination using Postman

**Throttling and Rate Limiting**
- Understanding API throttling
- AnonRateThrottle
- UserRateThrottle
- ScopedRateThrottle
- Configuring DEFAULT_THROTTLE_CLASSES
- Configuring DEFAULT_THROTTLE_RATES
- Setting throttle_scope on API views
- Applying different rate limits to different endpoints
- Testing throttling with Postman
- Understanding HTTP 429 (Too Many Requests)

**API Testing**
- Testing endpoints using Postman
- Testing multiple user accounts
- Testing authentication and permissions
- Testing filtering, searching, ordering, and pagination
- Testing throttling and rate limits
- Testing role-based access control
- Debugging API errors

### 5. Advanced_DRf

A hands-on Django REST Framework project focused on advanced serializers, relationships, background tasks, and API development.

**Advanced Serializers — Completed**
- Nested Serializers
- Writable Nested Serializers
- Custom create() and update() methods
- PUT and PATCH operations
- Field-level and object-level validation
- Writable ManyToMany relationships
- Read-only and Write-only fields
- SerializerMethodField
- Custom serializer fields and methods

**Background Task Processing**
- Understanding Celery
- Configuring Celery with Django
- Setting up Redis as a message broker
- Running Redis using Docker
- Creating background tasks with shared_task
- Executing asynchronous tasks using delay()
- Running and testing the Celery worker on Windows

**Next Topics**
- Generic Views and Mixins
- ViewSets
- Routers
- API testing with Postman


**Status:** In Progress (Core implementation and testing completed; final cleanup and documentation remaining.)

[View Project](DRF_Authentication/README.md)

## Repository Structure

```text
Intern_work/
│
├── AuthenticationAPI/
├── drf_todo/
├── UnderstandingAPI/
├── DRF_Authentication/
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
- Django REST Knox
- django-filter
- PostgreSQL / SQLite
- Postman
- Git & GitHub
- Docker

## Upcoming Learning Topics

- Advanced API security
- Budget Management System (Main Portfolio Project)
- Free deployment

## Learning Approach

I learn primarily through practical implementation: writing code, testing API requests, observing outputs and errors, debugging problems, and understanding why things work.

This repository will continue to grow as I explore more backend development concepts and build additional projects.

## Goal

Build strong backend development fundamentals and become job-ready for an entry-level Python/Django Backend Developer position.
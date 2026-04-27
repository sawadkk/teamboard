# TeamBoard — AI Knowledge Base API

A B2B backend API for an AI-powered knowledge base platform built with Django and Django REST Framework. Companies register, receive API keys, query a curated Q&A database, and platform admins track usage via a dashboard endpoint.

## Setup

### Prerequisites
- Python 3.10+
- Docker Desktop

### Database

Start PostgreSQL via Docker:

```bash
docker run --name teamboard-db -e POSTGRES_DB=teamboard -e POSTGRES_USER=teamboard_user -e POSTGRES_PASSWORD=teamboard_pass -p 5432:5432 -d postgres:16
```

### Environment Variables

Create a `.env` file in the project root:

```
DB_NAME=teamboard
DB_USER=teamboard_user
DB_PASSWORD=teamboard_pass
DB_HOST=localhost
DB_PORT=5432
SECRET_KEY=django-insecure-your-random-secret-key-here
```

### Install and Run

```bash
git clone https://github.com/sawadkk/teamboard.git
cd teamboard
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_kb
python manage.py runserver
```

Server runs at `http://127.0.0.1:8000/`

### Seed Knowledge Base

The `seed_kb` management command populates 10 Q&A entries across categories: API, database, cloud, framework, and general.

```bash
python manage.py seed_kb
```

## Endpoints

### Authentication (Public)

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/auth/register/` | Register a company, returns JWT + API key |
| POST | `/api/auth/login/` | Login, returns JWT + company details |

### Knowledge Base (Protected — JWT required)

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/kb/query/` | Search KB entries by keyword |

### Admin (Protected — Admin role required)

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/api/admin/usage-summary/` | Platform usage statistics |

## Authentication

All protected endpoints require a JWT Bearer token in the Authorization header:

```
Authorization: Bearer <access_token>
```

Tokens are obtained via the register or login endpoints.

## Postman Screenshots

### Register — 201 Created
![Register Success](screenshots/01_register_success.png)

### Register — 400 Duplicate Username
![Register Duplicate](screenshots/02_register_duplicate.png)

### Login — 200 OK
![Login Success](screenshots/03_login_success.png)

### Login — 401 Invalid Credentials
![Login Invalid](screenshots/04_login_invalid.png)

### KB Query — 401 No Token
![Query No Token](screenshots/05_query_no_token.png)

### KB Query — 200 With Results
![Query Success](screenshots/06_query_success.png)

### KB Query — 200 No Results (count: 0)
![Query No Results](screenshots/07_query_no_results.png)

### Usage Summary — 403 Client Forbidden
![Usage Client 403](screenshots/08_usage_client_403.png)

### Usage Summary — 200 Admin Success
![Usage Admin Success](screenshots/09_usage_admin_success.png)

## Design Decision

The KB query endpoint wraps both the search and QueryLog creation inside `transaction.atomic()`. This ensures that if the log write fails, the response is not sent — maintaining consistency between what the API reports and what the database records. QueryLog entries are written even when results count is zero, because usage-based billing tracks queries made, not answers found.

The Company profile and API key are auto-generated via a `post_save` signal on the User model rather than being created manually in the register view. This decouples user creation from company provisioning and follows the same signal pattern used throughout the course.

## Project Structure

```
teamboard/
├── manage.py
├── requirements.txt
├── .env
├── teamboard/
│   ├── settings.py
│   └── urls.py
├── api/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── signals.py
│   ├── permissions.py
│   ├── apps.py
│   ├── management/
│   │   └── commands/
│   │       └── seed_kb.py
│   └── migrations/
└── screenshots/
```

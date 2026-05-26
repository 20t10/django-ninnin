# Django Ninja CRUD Example

โปรเจกต์ตัวอย่างการทำ CRUD API ด้วย **Django Ninja** (v1.6+) 
ใช้ Pydantic Schema, async ORM, pytest + factory_boy

## Tech Stack

- **Django 5.2+** — Web framework
- **Django Ninja 1.6+** — API framework (FastAPI-style for Django)
- **Pydantic v2** — Request/Response validation
- **SQLite** — Database (dev)
- **pytest** + **pytest-django** + **pytest-asyncio** — Testing
- **factory_boy** + **Faker** — Test fixtures

## Project Structure

```
djangonaut/          # Django project settings & root URL
first/               # Example app
├── models.py        # Django ORM User model
├── schemas.py       # Pydantic schemas (validate in/out)
├── api.py           # Async CRUD endpoints (Router)
├── factories.py     # factory_boy UserFactory
├── tests.py         # Async pytest tests
├── admin.py
└── apps.py
```

## Quick Start

```bash
# 1. Activate venv
source .venv/bin/activate

# 2. Run migrations
python manage.py migrate

# 3. Start dev server
python manage.py runserver
```

Open http://localhost:8000/api/docs for Swagger UI

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/api/users/` | Create user |
| `GET` | `/api/users/` | List all users |
| `GET` | `/api/users/{id}/` | Get user by ID |
| `PUT` | `/api/users/{id}/` | Partial update user |
| `DELETE` | `/api/users/{id}/` | Delete user |

## Run Tests

```bash
source .venv/bin/activate
python -m pytest -v
```

หรือเจาะจงไฟล์:

```bash
python -m pytest first/tests.py -v
```

## Key Concepts (Django Ninja vs DRF)

| Concern | DRF | Django Ninja |
|---------|-----|--------------|
| Validation | `serializers.py` | `schemas.py` (Pydantic) |
| Views | Class-based (`ModelViewSet`) | Function-based + decorators |
| Routes | `urls.py` + router registry | Router in `api.py` |
| Async | Limited | `async def` + async ORM |
| API Docs | Browsable API | Swagger `/api/docs` |
| Testing | `APIClient` | `TestClient` / `TestAsyncClient` |

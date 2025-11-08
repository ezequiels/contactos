# Setup Guide - Libreta de Contactos API

## Prerequisites

- Python 3.9+
- PostgreSQL 13+
- Redis 6+

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd contactos
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up environment variables

```bash
cp .env.example .env
```

Edit `.env` and configure:
- `DATABASE_URL`: Your PostgreSQL connection string
- `REDIS_URL`: Your Redis connection string
- `SECRET_KEY`: A strong secret key for JWT (generate with: `openssl rand -hex 32`)

Example `.env`:
```
DATABASE_URL=postgresql://postgres:password@localhost:5432/contactos
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-generated-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Set up PostgreSQL database

```bash
# Create the database
createdb contactos

# Or using psql:
psql -U postgres
CREATE DATABASE contactos;
\q
```

### 6. Run database migrations

```bash
# Generate initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

### 7. Start Redis

```bash
# macOS with Homebrew
brew services start redis

# Linux
sudo systemctl start redis

# Or run directly
redis-server
```

### 8. Run the application

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

- API Documentation: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

## Quick Start

### Register a user

```bash
curl -X POST "http://localhost:8000/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "securepassword"
  }'
```

### Get an access token

```bash
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=testuser&password=securepassword"
```

### Create a contact (with token)

```bash
curl -X POST "http://localhost:8000/contactos/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Juan",
    "apellido": "Pérez",
    "email": "juan@example.com",
    "telefono": "+1234567890"
  }'
```

## Development

### Running tests

```bash
pytest
```

### Database migrations

```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Rollback one migration
alembic downgrade -1

# Show current revision
alembic current

# Show migration history
alembic history
```

### Code formatting

```bash
# Install development dependencies
pip install black flake8 mypy

# Format code
black app/

# Lint code
flake8 app/

# Type checking
mypy app/
```

## Troubleshooting

### Database connection issues

- Ensure PostgreSQL is running: `pg_isready`
- Check DATABASE_URL in `.env`
- Verify database exists: `psql -l`

### Redis connection issues

- Ensure Redis is running: `redis-cli ping` (should return PONG)
- Check REDIS_URL in `.env`

### Import errors

- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

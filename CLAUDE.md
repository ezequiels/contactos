# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a multi-user contact book system with a FastAPI backend. The technical specification in README.md outlines a three-phase development approach:

1. **Phase 1**: FastAPI REST API with OAuth2/JWT authentication, PostgreSQL database, and Redis caching
2. **Phase 2**: Docker containerization with separate containers for Frontend (React), Backend (FastAPI), PostgreSQL, and Redis
3. **Phase 3**: Cross-platform mobile app (React Native or Flutter)

## Architecture

The system follows a microservices-oriented architecture:

- **Backend API**: FastAPI (Python) with OAuth2 password flow and JWT tokens
- **Database**: PostgreSQL for relational data storage
- **Caching**: Redis for frequent queries and scalability
- **Frontend**: React (to be containerized separately)
- **Mobile**: Future React Native or Flutter app consuming the same API

### Data Model

Three core entities with specific relationships:

- **Usuario**: User accounts with authentication credentials
- **Contacto**: Contact information owned by users (nombre, segundo_nombre, apellido, fecha_nacimiento, direccion, telefono, email)
- **Relación**: Bidirectional relationships between users/contacts with states: `pendiente` (pending request), `aceptada` (accepted friendship), `bloqueada` (blocked)

## Key API Endpoints

| Method | Route              | Purpose                          |
|--------|-------------------|----------------------------------|
| POST   | /token            | Login and JWT token generation   |
| GET    | /contactos/       | List user's contacts             |
| POST   | /contactos/       | Create new contact               |
| POST   | /relaciones/      | Send friendship request          |
| PUT    | /relaciones/{id}  | Accept or block request          |
| DELETE | /contactos/{id}   | Delete contact                   |

## Security Requirements

- Password hashing with bcrypt
- JWT token validation on all protected routes
- OAuth2 password flow for authentication
- HTTPS mandatory for transport security
- Protection against CSRF, XSS, and common attacks

## Project Structure

```
contactos/
├── app/
│   ├── core/           # Core functionality (config, database, security, redis)
│   ├── models/         # SQLAlchemy models (Usuario, Contacto, Relacion)
│   ├── schemas/        # Pydantic schemas for validation
│   ├── crud/           # Database CRUD operations
│   ├── routers/        # API route handlers
│   └── main.py         # FastAPI application entry point
├── alembic/            # Database migrations
├── requirements.txt    # Python dependencies
└── .env.example        # Environment variables template
```

## Development Commands

### Environment Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template and configure
cp .env.example .env
# Edit .env with your database and Redis URLs, and generate a SECRET_KEY
```

### Database Setup

```bash
# Create PostgreSQL database
createdb contactos

# Generate initial migration (if models changed)
alembic revision --autogenerate -m "Description"

# Run migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1

# View migration history
alembic history
```

### Running the Application

```bash
# Start development server (with auto-reload)
uvicorn app.main:app --reload

# Start on specific host/port
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Production mode (without reload)
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Redis

```bash
# Start Redis (macOS with Homebrew)
brew services start redis

# Start Redis (Linux)
sudo systemctl start redis

# Test Redis connection
redis-cli ping  # Should return PONG
```

### API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Testing API

```bash
# Register a user
curl -X POST "http://localhost:8000/register" \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@example.com","password":"pass123"}'

# Get token
curl -X POST "http://localhost:8000/token" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test&password=pass123"

# Use authenticated endpoints (replace TOKEN)
curl -H "Authorization: Bearer TOKEN" http://localhost:8000/contactos/
```

## Future Considerations

- **Data Portability**: API endpoints for exporting/importing contacts in JSON/CSV
- **Scalability**: Kubernetes deployment with replicas and autoscaling
- **Monitoring**: System health monitoring and alerting
- **Mobile Integration**: JWT-based authentication for mobile apps with real-time notifications

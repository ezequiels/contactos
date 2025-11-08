from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.routers import auth_router, contactos_router, relaciones_router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Libreta de Contactos API",
    description="API RESTful para gestión de contactos multiusuario con autenticación OAuth2/JWT",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(contactos_router)
app.include_router(relaciones_router)


@app.get("/")
async def root():
    """
    Root endpoint
    """
    return {
        "message": "Libreta de Contactos API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy"}

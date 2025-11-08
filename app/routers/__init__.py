from .auth import router as auth_router
from .contactos import router as contactos_router
from .relaciones import router as relaciones_router

__all__ = ["auth_router", "contactos_router", "relaciones_router"]

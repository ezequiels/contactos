from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_active_user
from app.core.redis_client import get_cache, set_cache, delete_pattern
from app.models.usuario import Usuario
from app.schemas.contacto import ContactoCreate, ContactoUpdate, ContactoResponse
from app.crud import contacto as contacto_crud
import json

router = APIRouter(prefix="/contactos", tags=["contactos"])


@router.get("/", response_model=List[ContactoResponse])
async def list_contactos(
    skip: int = 0,
    limit: int = 100,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get all contacts for the current user
    """
    # Try to get from cache
    cache_key = f"contactos:user:{current_user.id}:skip:{skip}:limit:{limit}"
    cached_data = get_cache(cache_key)
    if cached_data:
        return cached_data

    # Get from database
    contactos = contacto_crud.get_contactos(db, user_id=current_user.id, skip=skip, limit=limit)

    # Convert to dict for caching
    result = [ContactoResponse.model_validate(c).model_dump() for c in contactos]

    # Cache for 5 minutes
    set_cache(cache_key, result, expire=300)

    return contactos


@router.post("/", response_model=ContactoResponse, status_code=status.HTTP_201_CREATED)
async def create_contacto(
    contacto: ContactoCreate,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Create a new contact
    """
    db_contacto = contacto_crud.create_contacto(db, contacto=contacto, user_id=current_user.id)

    # Invalidate cache for this user's contacts
    delete_pattern(f"contactos:user:{current_user.id}:*")

    return db_contacto


@router.get("/{contacto_id}", response_model=ContactoResponse)
async def get_contacto(
    contacto_id: int,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get a specific contact by ID
    """
    db_contacto = contacto_crud.get_contacto(db, contacto_id=contacto_id, user_id=current_user.id)
    if db_contacto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contact not found")
    return db_contacto


@router.put("/{contacto_id}", response_model=ContactoResponse)
async def update_contacto(
    contacto_id: int,
    contacto: ContactoUpdate,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Update a contact
    """
    db_contacto = contacto_crud.update_contacto(
        db, contacto_id=contacto_id, contacto=contacto, user_id=current_user.id
    )
    if db_contacto is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contact not found")

    # Invalidate cache
    delete_pattern(f"contactos:user:{current_user.id}:*")

    return db_contacto


@router.delete("/{contacto_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_contacto(
    contacto_id: int,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Delete a contact
    """
    success = contacto_crud.delete_contacto(db, contacto_id=contacto_id, user_id=current_user.id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Contact not found")

    # Invalidate cache
    delete_pattern(f"contactos:user:{current_user.id}:*")

    return None

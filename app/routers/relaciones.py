from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.security import get_current_active_user
from app.core.redis_client import get_cache, set_cache, delete_pattern
from app.models.usuario import Usuario
from app.schemas.relacion import RelacionCreate, RelacionUpdate, RelacionResponse
from app.crud import relacion as relacion_crud
from app.crud import contacto as contacto_crud

router = APIRouter(prefix="/relaciones", tags=["relaciones"])


@router.get("/", response_model=List[RelacionResponse])
async def list_relaciones(
    skip: int = 0,
    limit: int = 100,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get all relationships for the current user
    """
    # Try to get from cache
    cache_key = f"relaciones:user:{current_user.id}:skip:{skip}:limit:{limit}"
    cached_data = get_cache(cache_key)
    if cached_data:
        return cached_data

    # Get from database
    relaciones = relacion_crud.get_relaciones(db, user_id=current_user.id, skip=skip, limit=limit)

    # Convert to dict for caching
    result = [RelacionResponse.model_validate(r).model_dump() for r in relaciones]

    # Cache for 5 minutes
    set_cache(cache_key, result, expire=300)

    return relaciones


@router.post("/", response_model=RelacionResponse, status_code=status.HTTP_201_CREATED)
async def create_relacion(
    relacion: RelacionCreate,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Create a new relationship (send friendship request)
    """
    # Verify that the contact exists and belongs to the user
    contacto = contacto_crud.get_contacto(db, contacto_id=relacion.contacto_id, user_id=current_user.id)
    if contacto is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Contact not found or does not belong to you"
        )

    db_relacion = relacion_crud.create_relacion(db, relacion=relacion, user_id=current_user.id)

    # Invalidate cache
    delete_pattern(f"relaciones:user:{current_user.id}:*")

    return db_relacion


@router.get("/{relacion_id}", response_model=RelacionResponse)
async def get_relacion(
    relacion_id: int,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Get a specific relationship by ID
    """
    db_relacion = relacion_crud.get_relacion(db, relacion_id=relacion_id, user_id=current_user.id)
    if db_relacion is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Relationship not found")
    return db_relacion


@router.put("/{relacion_id}", response_model=RelacionResponse)
async def update_relacion(
    relacion_id: int,
    relacion: RelacionUpdate,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Update a relationship status (accept or block friendship request)
    """
    db_relacion = relacion_crud.update_relacion(
        db, relacion_id=relacion_id, relacion=relacion, user_id=current_user.id
    )
    if db_relacion is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Relationship not found")

    # Invalidate cache
    delete_pattern(f"relaciones:user:{current_user.id}:*")

    return db_relacion


@router.delete("/{relacion_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_relacion(
    relacion_id: int,
    current_user: Usuario = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """
    Delete a relationship
    """
    success = relacion_crud.delete_relacion(db, relacion_id=relacion_id, user_id=current_user.id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Relationship not found")

    # Invalidate cache
    delete_pattern(f"relaciones:user:{current_user.id}:*")

    return None

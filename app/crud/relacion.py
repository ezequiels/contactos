from sqlalchemy.orm import Session
from app.models.relacion import Relacion, EstadoRelacion
from app.schemas.relacion import RelacionCreate, RelacionUpdate
from typing import List, Optional


def get_relacion(db: Session, relacion_id: int, user_id: int) -> Optional[Relacion]:
    """Get a relationship by ID for a specific user"""
    return db.query(Relacion).filter(
        Relacion.id == relacion_id,
        Relacion.usuario_id == user_id
    ).first()


def get_relaciones(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Relacion]:
    """Get all relationships for a user"""
    return db.query(Relacion).filter(Relacion.usuario_id == user_id).offset(skip).limit(limit).all()


def create_relacion(db: Session, relacion: RelacionCreate, user_id: int) -> Relacion:
    """Create a new relationship"""
    db_relacion = Relacion(
        usuario_id=user_id,
        contacto_id=relacion.contacto_id,
        estado=EstadoRelacion.pendiente
    )
    db.add(db_relacion)
    db.commit()
    db.refresh(db_relacion)
    return db_relacion


def update_relacion(db: Session, relacion_id: int, relacion: RelacionUpdate, user_id: int) -> Optional[Relacion]:
    """Update a relationship status"""
    db_relacion = get_relacion(db, relacion_id, user_id)
    if db_relacion is None:
        return None

    db_relacion.estado = relacion.estado
    db.commit()
    db.refresh(db_relacion)
    return db_relacion


def delete_relacion(db: Session, relacion_id: int, user_id: int) -> bool:
    """Delete a relationship"""
    db_relacion = get_relacion(db, relacion_id, user_id)
    if db_relacion is None:
        return False

    db.delete(db_relacion)
    db.commit()
    return True

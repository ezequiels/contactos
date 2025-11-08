from sqlalchemy.orm import Session
from app.models.contacto import Contacto
from app.schemas.contacto import ContactoCreate, ContactoUpdate
from typing import List, Optional


def get_contacto(db: Session, contacto_id: int, user_id: int) -> Optional[Contacto]:
    """Get a contact by ID for a specific user"""
    return db.query(Contacto).filter(
        Contacto.id == contacto_id,
        Contacto.user_id == user_id
    ).first()


def get_contactos(db: Session, user_id: int, skip: int = 0, limit: int = 100) -> List[Contacto]:
    """Get all contacts for a user"""
    return db.query(Contacto).filter(Contacto.user_id == user_id).offset(skip).limit(limit).all()


def create_contacto(db: Session, contacto: ContactoCreate, user_id: int) -> Contacto:
    """Create a new contact"""
    db_contacto = Contacto(**contacto.model_dump(), user_id=user_id)
    db.add(db_contacto)
    db.commit()
    db.refresh(db_contacto)
    return db_contacto


def update_contacto(db: Session, contacto_id: int, contacto: ContactoUpdate, user_id: int) -> Optional[Contacto]:
    """Update a contact"""
    db_contacto = get_contacto(db, contacto_id, user_id)
    if db_contacto is None:
        return None

    update_data = contacto.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_contacto, field, value)

    db.commit()
    db.refresh(db_contacto)
    return db_contacto


def delete_contacto(db: Session, contacto_id: int, user_id: int) -> bool:
    """Delete a contact"""
    db_contacto = get_contacto(db, contacto_id, user_id)
    if db_contacto is None:
        return False

    db.delete(db_contacto)
    db.commit()
    return True

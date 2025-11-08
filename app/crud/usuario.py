from sqlalchemy.orm import Session
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate
from app.core.security import get_password_hash
from typing import Optional


def get_user_by_username(db: Session, username: str) -> Optional[Usuario]:
    """Get user by username"""
    return db.query(Usuario).filter(Usuario.username == username).first()


def get_user_by_email(db: Session, email: str) -> Optional[Usuario]:
    """Get user by email"""
    return db.query(Usuario).filter(Usuario.email == email).first()


def create_user(db: Session, user: UsuarioCreate) -> Usuario:
    """Create a new user"""
    hashed_password = get_password_hash(user.password)
    db_user = Usuario(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

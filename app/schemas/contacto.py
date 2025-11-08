from pydantic import BaseModel, EmailStr
from datetime import date
from typing import Optional


class ContactoBase(BaseModel):
    nombre: str
    segundo_nombre: Optional[str] = None
    apellido: str
    fecha_nacimiento: Optional[date] = None
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[EmailStr] = None


class ContactoCreate(ContactoBase):
    pass


class ContactoUpdate(BaseModel):
    nombre: Optional[str] = None
    segundo_nombre: Optional[str] = None
    apellido: Optional[str] = None
    fecha_nacimiento: Optional[date] = None
    direccion: Optional[str] = None
    telefono: Optional[str] = None
    email: Optional[EmailStr] = None


class ContactoResponse(ContactoBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True


class Contacto(ContactoResponse):
    pass

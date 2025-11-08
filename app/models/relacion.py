from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from app.core.database import Base


class EstadoRelacion(str, enum.Enum):
    pendiente = "pendiente"
    aceptada = "aceptada"
    bloqueada = "bloqueada"


class Relacion(Base):
    __tablename__ = "relaciones"

    id = Column(Integer, primary_key=True, index=True)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    contacto_id = Column(Integer, ForeignKey("contactos.id"), nullable=False)
    estado = Column(Enum(EstadoRelacion), default=EstadoRelacion.pendiente, nullable=False)
    fecha_creacion = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    usuario = relationship("Usuario", back_populates="relaciones")
    contacto = relationship("Contacto")

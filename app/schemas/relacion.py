from pydantic import BaseModel
from datetime import datetime
from app.models.relacion import EstadoRelacion


class RelacionBase(BaseModel):
    contacto_id: int


class RelacionCreate(RelacionBase):
    pass


class RelacionUpdate(BaseModel):
    estado: EstadoRelacion


class RelacionResponse(RelacionBase):
    id: int
    usuario_id: int
    estado: EstadoRelacion
    fecha_creacion: datetime

    class Config:
        from_attributes = True


class Relacion(RelacionResponse):
    pass

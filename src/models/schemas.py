from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UsuarioBaseSchema(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)

class UsuarioSchema(BaseModel):
    nombre: str = Field(min_length=3, max_length=50)

class TaskSchema(BaseModel):
    titulo: str = Field(min_length=1, max_length=100)
    descripcion: Optional[str] = None
    prioridad: str = "Media"
    clasificacion: str = "Personal"

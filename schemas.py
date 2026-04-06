from pydantic import BaseModel, Field
from typing import Optional

class CrearTarea(BaseModel):
    """
    Modelo para crear tareas.
    """
    titulo: str = Field(min_length=3, max_length=100) # Un tamaño de texto de entre 3 y 100
    descripcion: str = Field(default="", max_length=300) # Un tamaño de texto maximo de 100, vacío por defecto
    prioridad: int = Field(default=1, ge=1, le=3) # Por defecto 1 | Debe ser >= 0 | Debe ser < 3
    # La prioridad se manejara asi: 1 = low, 2 = medio, 3 = alta

class ActualizarTarea(BaseModel):
    """
    - Modelo que sigue la estructura de la creación de tareas, pero los miembros de la clase son opcionales ahora.
    - Se agregará al final un nuevo miembro del tipo bool 'completada'.

    ¿Por qué todos son opcionales?
    - Porque si solo quiero actualizar el estado de una tarea a completada, no necesito título, descripción, etc. Otra vez

    Optional[str] Significa que puede ser 'str' o 'None'
    """
    titulo: Optional[str] = Field(default=None, min_length=3, max_length=100) # Opcional | Por defecto vacío, mismos límites.
    descripcion: Optional[str] = Field(default=None, max_length=300)
    prioridad: Optional[str] = Field(default=None, ge=1, le=3)

    # Nuevo atributo
    completada: Optional[bool] = None # Opcional | Por defecto vacío.

class TareaRespuesta(BaseModel):
    """
    Define exactamente qué campos devuelve la API al cliente.
    Sin él, FastAPI intentaría serializar el objeto SQLAlchemy directamente, lo que causaria errores.
    """
    id: int
    titulo: str
    descripcion: str
    completada: bool
    prioridad: int

    class Config:
        """
        Le dice a Pydantic que puede leer los datos desde los atributos de un objeto SQLAlchemy..
        Sin esto TareaRespuesta no sabria como leer un objeto tarea de SQLAlchemy.
        """
        from_attributes = True


# ----- Esquemas para Usuarios -----
# Schemas de Usuario
class UsuarioCrear(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: str
    password: str = Field(min_length=6)

class UsuarioRespuesta(BaseModel):
    id: int
    username: str
    email: str

    class Config:
        from_attributes = True

# Schemas de Token
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: str | None = None
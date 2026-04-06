from sqlalchemy import Column, Integer, String, Boolean
from database import Base

# --- Estructura Tarea ---
class Tarea(Base):
    __tablename__ = "tareas"

    id =            Column(Integer, primary_key=True, index=True)
    titulo =        Column(String(100), nullable=False)
    descripcion =   Column(String(300), default="")
    completada =    Column(Boolean, default=False)
    prioridad =     Column(Integer, default=1)

# --- Estructura usuarios
class Usuario(Base):
    __tablename__ = "usuarios"

    id =                Column(Integer, primary_key=True, index=True)
    username =          Column(String(50), unique=True, nullable=False)
    email =             Column(String(100), unique=True, nullable=False)
    hashed_password =   Column(String, nullable=False)
    # unique = True | para rechazar datos duplicados
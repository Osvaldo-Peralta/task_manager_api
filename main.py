# Importo FastAPI
from fastapi import FastAPI
from database import engine, Base
from routers import tareas
from routers import usuarios

# Crear las tablas en PostgreSQL si no existen
Base.metadata.create_all(bind=engine)
"""
- SQLAlchemy revisa si las tablas definidas en models.py ya existen en la DB.
- Si no existen las crea, si ya existe no modifica nada.
"""

app = FastAPI(title="Mi API de Tareas")

app.include_router(tareas.router)
app.include_router(usuarios.router)
# Le dice a FastAPI que registre todos los endpoints del router de tareas.

@app.get("/")
def inicio():
    return {"message": "✅ Aplicación iniciada "}


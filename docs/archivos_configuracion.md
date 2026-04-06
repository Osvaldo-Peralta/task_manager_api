# Archivos de configuración (Local + Repositorio)
## requirements.txt
Railway necesita saber que librerias instalar. Ejecutar desde dentro de la carpeta del proyecto:
```bash
pip freeze > requirements.txt
```
Este comando genera automáticamente un archivo con todas las dependencias necesarias y sus versiones exactas.

---

## Procfile
Le dice a Railway como ejecutar la aplicación.
Se requiere crear un archivo llamado `Procfile` (sin extensión) en la raiz del proyecto.
Su contenido es el siguiente:
```bash
web: uvicorn main:app --host 0.0.0.0 --port $PORT
```
Se parece mucho al comando de uvicorn que ejecuto localmente `uvicorn main:app --reload`, las 2 diferencias notables son:
```bash
--host 0.0.0.0    # Acepta conexiones externas, no solo locales.
--port $PORT      # Railway asigna el puerto dinámicamente via variable de entorno
```

---

## Adaptar la DB para producción
Actualmente, la DB `DATABASE_ULR` puede tener las credenciales hardcodeadas.
Railway en producción provee su propia DB PostgreSQL y la URL llega como variable de entorno.
Actualizar `database.py`:
```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
import  os

DATABASE_URL = os.environ.get("DATABASE_URL")

# Railway usa URL que empiezan con "postgres://" pero
# SQLAlchemy requiere "postgresql://" - Esto lo corrige automáticamente.
if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    pass
```

- `os.environ.get(DATABASE_URL)`: Lee la variable de entorno que Railway inyecta automáticamente
cuando se conecta a una base de datos de PostgreSQL en el proyecto.

---
## Adaptar `auth.py` para producción
La `SECRET_KEY` de inicio en `auth.py`. En producción Railway usará la variable de entorno
`SECRET_KEY` que configuráremos específicamente para producción.
Ejemplo:
```python
import os
SECRET_KEY = os.environ.get("SECRET_KEY", "clave_local_para_desarrollo")
```

- Agregar `import os` al inicio de `auth.py`.
- En producción de Railway se configurára la variable de entorno.

---

## Subir el proyecto a GitHub
Primero inicializar el repositorio. Desde la raiz del proyecto:
```bash
git init 
git add .
git commit -m "Primer commit - API de tareas completa"
```

Luego en GitHub, crear el repositorio que recibira el proyecto. Se conecta:
```bash
git remote add origin https://github.com/usuario/repositorio # Link del repositorio en GitHub
git branch -M main
git push -u origin main
```
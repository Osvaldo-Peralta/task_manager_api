from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
import os
from dotenv import load_dotenv
load_dotenv()

# Cadena de conexión a la base de datos
DATABASE_URL = os.getenv('DATABASE_URL')

# Railway usa URL que empiezan con "postgres://" pero
# SQLAlchemy requiere "postgresql://" - Esto lo corrige automáticamente.

if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# El engine -> Conexión a la DB (PostgreSQL)
engine = create_engine(DATABASE_URL)

# Fabricar la sesión
SessionLocal = sessionmaker(bind=engine)

# Clase base de la que heredaran todos los modelos
class Base(DeclarativeBase):
    pass
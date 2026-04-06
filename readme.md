# ToDo API

## Estructura base actualizada
```text
todo_api/
├── main.py
├── models.py
├── database.py    ← nuevo
└── schemas.py     ← nuevo (renombramos models.py)
```
- `database.py` — todo lo relacionado a la conexión con PostgreSQL
- `schemas.py` — los modelos Pydantic (tipado, lo que antes era models.py)
- `models.py` — ahora será exclusivamente los modelos de SQLAlchemy (las tablas)

Esta separación es la convención que usan proyectos reales. schemas = forma de los datos que entran/salen de la API. models = forma de los datos en la base de datos.
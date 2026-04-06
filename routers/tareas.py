from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from auth import get_current_user
import models, schemas


router = APIRouter(
    prefix="/tareas",
    tags=["Tareas"]
)

# Dependencia -> Crea y cierra la sesión por cada petición
def get_db():
    db = SessionLocal()
    try:
        yield db # yield pausa la sesión y entrega la session al endpoint.
        # Cuando el endpoint termina, la función continua.
    finally:
        # Asegura que la sesión siempre se cierre, incluso si hay un error.
        db.close()

# --- Endpoints --- #

# Obtener tareas
@router.get("", response_model=list[schemas.TareaRespuesta])
def obtener_tareas(completada: bool = None,
                   prioridad: int = None,
                   db: Session = Depends(get_db),
                   usuario_actual: models.Usuario = Depends(get_current_user)):
    """
    response_model: Le dice a FastAPI qué schema de Pydantic usar para serializar la respuesta.
    Depends(get_db): Es el sistema de inyección de dependencias de FastAPI
    """
    query = db.query(models.Tarea)

    if completada is not None:
        query = query.filter(models.Tarea.completada == completada)
    if prioridad is not None:
        query = query.filter(models.Tarea.prioridad == prioridad)

    return query.all()

# Buscar una tarea por ID
@router.get("/{tarea_id}", response_model=schemas.TareaRespuesta)
def obtener_tarea(tarea_id: int, db: Session = Depends(get_db),
                  usuario_actual: models.Usuario = Depends(get_current_user)):
    tarea = db.query(models.Tarea).filter(models.Tarea.id == tarea_id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail=f"Tarea no encontrada")
    return tarea

# Crear una tarea nueva
@router.post("", response_model=schemas.TareaRespuesta, status_code=201)
def crear_tarea(tarea: schemas.CrearTarea, db: Session = Depends(get_db),
                usuario_actual: models.Usuario = Depends(get_current_user)):
    nueva_tarea = models.Tarea(**tarea.model_dump())
    db.add(nueva_tarea)
    db.commit()
    db.refresh(nueva_tarea) # Después de un commit, el obj en memoria puede estar desactualizado
    # Así que sincroniza el obj con lo que quedo guardado en la DB
    return nueva_tarea

@router.put("/{tarea_id}", response_model=schemas.TareaRespuesta)
def actualizar_tarea(tarea_id: int, datos: schemas.ActualizarTarea, db: Session = Depends(get_db),
                     usuario_actual: models.Usuario = Depends(get_current_user)):
    tarea = db.query(models.Tarea).filter(models.Tarea.id == tarea_id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail=f"Tarea no encontrada")

    for campo, valor in datos.model_dump(exclude_none=True).items():
        setattr(tarea, campo, valor)
        # Una forma dinámica de actualizar atributos, actualizar el diccionario completo por vez.
        # Evita tener que actualizar atributo por atributo

    db.commit()
    db.refresh(tarea)
    return tarea

@router.delete("/{tarea_id}", response_model=schemas.TareaRespuesta)
def eliminar_tarea(tarea_id: int, db: Session = Depends(get_db),
                   current_user: models.Usuario = Depends(get_current_user)):
    tarea = db.query(models.Tarea).filter(models.Tarea.id == tarea_id).first()
    if not tarea:
        raise HTTPException(status_code=404, detail=f"Tarea no encontrada")

    db.delete(tarea)
    db.commit()
    return {"mensaje": f"Tarea {tarea_id} eliminada"}
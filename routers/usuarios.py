from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from database import SessionLocal
import models, schemas, auth

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuarios"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/registro", response_model=schemas.UsuarioRespuesta, status_code=201)
def registrar_usuario(usuario: schemas.UsuarioCrear, db: Session = Depends(get_db)):
    # Verificar que username y email no existan
    if db.query(models.Usuario).filter(models.Usuario.username == usuario.username).first():
        raise HTTPException(status_code=400, detail="El username ya está en uso")
    if db.query(models.Usuario).filter(models.Usuario.email == usuario.email).first():
        raise HTTPException(status_code=400, detail="El email ya está en uso")

    nuevo_usuario = models.Usuario(
        username=usuario.username,
        email=usuario.email,
        hashed_password=auth.hashear_password(usuario.password)
    )
    db.add(nuevo_usuario)
    db.commit()
    db.refresh(nuevo_usuario)
    return nuevo_usuario

@router.post("/login", response_model=schemas.Token)
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    usuario = db.query(models.Usuario).filter(
        models.Usuario.username == form.username
    ).first()

    if not usuario or not auth.verificar_password(form.password, usuario.hashed_password):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")

    token = auth.crear_token({"sub": usuario.username})
    return {"access_token": token, "token_type": "bearer"}
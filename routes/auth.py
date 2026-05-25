from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.usuario import Usuario
from schemas.usuario import UsuarioOut, UsuarioCreate, LoginDTO, LoginOut
from services.auth_service import hash_password, verify_password, create_token

router = APIRouter(prefix="/api/auth", tags=["Autenticação"])

@router.post("/register", response_model=UsuarioOut)
def register(dto: UsuarioCreate, db: Session = Depends(get_db)):
    if db.query(Usuario).filter(Usuario.email == dto.email).first():
        raise HTTPException(400, "Email já cadastrado")
    usuario = Usuario(email=dto.email, senha=hash_password(dto.senha), nome=dto.nome)
    db.add(usuario)
    db.commit()
    db.refresh(usuario)
    return usuario

@router.post("/login", response_model=LoginOut)
def login(dto: LoginDTO, db: Session = Depends(get_db)):
    usuario = db.query(Usuario).filter(Usuario.email == dto.email).first()
    if not usuario or not verify_password(dto.senha, usuario.senha):
        raise HTTPException(401, "Email ou senha inválidos")
    token = create_token(usuario.email)
    return LoginOut(token=token, usuario=usuario)

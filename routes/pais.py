from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import Optional
from database import get_db
from schemas.pais import PaisCreate, PaisUpdate, PaisOut
from services import pais_service

router = APIRouter(prefix="/api/pais", tags=["Pais"])

@router.get("/")
def listar_pais(
    termo: Optional[str] = Query(None, description="Buscar por nome, filho ou telefone"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Lista todos os pais"""
    return pais_service.get_all(db, "escola", termo, skip, limit)

@router.get("/estatisticas")
def estatisticas(db: Session = Depends(get_db)):
    """Dashboard com estatísticas"""
    return pais_service.get_estatisticas(db, "escola")

@router.get("/{pais_id}", response_model=PaisOut)
def buscar_pais(pais_id: int, db: Session = Depends(get_db)):
    """Busca um pai específico"""
    return pais_service.get_by_id(db, pais_id, "escola")

@router.post("/", response_model=PaisOut, status_code=201)
def criar_pais(dto: PaisCreate, db: Session = Depends(get_db)):
    """Cria um novo registro de pai"""
    return pais_service.create(db, dto, "escola")

@router.put("/{pais_id}", response_model=PaisOut)
def atualizar_pais(pais_id: int, dto: PaisUpdate, db: Session = Depends(get_db)):
    """Atualiza um registro de pai"""
    return pais_service.update(db, pais_id, dto, "escola")

@router.delete("/{pais_id}")
def deletar_pais(pais_id: int, db: Session = Depends(get_db)):
    """Deleta um registro de pai"""
    pais_service.delete(db, pais_id, "escola")
    return {"mensagem": "Registro deletado com sucesso"}

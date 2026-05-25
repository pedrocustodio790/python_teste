from sqlalchemy.orm import Session
from fastapi import HTTPException
from models.pais import Pais
from schemas.pais import PaisCreate, PaisUpdate
from typing import Optional

def get_all(db: Session, dominio: str, termo: Optional[str] = None, skip: int = 0, limit: int = 20):
    """Lista todos os pais do domínio, com busca opcional"""
    query = db.query(Pais).filter(Pais.dominio == dominio)
    
    if termo:
        termo = f"%{termo.lower()}%"
        query = query.filter(
            (Pais.nome.ilike(termo)) | 
            (Pais.nome_filho.ilike(termo)) |
            (Pais.telefone.ilike(termo))
        )
    
    total = query.count()
    items = query.offset(skip).limit(limit).all()
    
    return {"total": total, "items": items}

def get_by_id(db: Session, pais_id: int, dominio: str) -> Pais:
    """Busca um pai pelo ID, validando o domínio"""
    pais = db.query(Pais).filter(Pais.id == pais_id, Pais.dominio == dominio).first()
    if not pais:
        raise HTTPException(404, "Pai não encontrado")
    return pais

def create(db: Session, dto: PaisCreate, dominio: str) -> Pais:
    """Cria um novo registro de pai"""
    pais = Pais(
        nome=dto.nome,
        telefone=dto.telefone,
        email=dto.email,
        nome_filho=dto.nome_filho,
        turma_filho=dto.turma_filho,
        mensalidade_paga=dto.mensalidade_paga,
        observacoes=dto.observacoes,
        dominio=dominio
    )
    db.add(pais)
    db.commit()
    db.refresh(pais)
    return pais

def update(db: Session, pais_id: int, dto: PaisUpdate, dominio: str) -> Pais:
    """Atualiza um registro de pai"""
    pais = get_by_id(db, pais_id, dominio)
    
    # Atualiza apenas os campos enviados
    update_data = dto.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(pais, field, value)
    
    db.commit()
    db.refresh(pais)
    return pais

def delete(db: Session, pais_id: int, dominio: str):
    """Deleta um registro de pai"""
    pais = get_by_id(db, pais_id, dominio)
    db.delete(pais)
    db.commit()

def get_estatisticas(db: Session, dominio: str):
    """Dashboard: estatísticas do domínio"""
    total = db.query(Pais).filter(Pais.dominio == dominio).count()
    mensalidade_paga = db.query(Pais).filter(
        Pais.dominio == dominio, 
        Pais.mensalidade_paga == True
    ).count()
    mensalidade_pendente = total - mensalidade_paga
    
    return {
        "total_pais": total,
        "mensalidade_paga": mensalidade_paga,
        "mensalidade_pendente": mensalidade_pendente
    }

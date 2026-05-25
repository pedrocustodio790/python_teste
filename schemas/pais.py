from pydantic import BaseModel
from typing import Optional

class PaisCreate(BaseModel):
    nome: str
    telefone: str
    email: Optional[str] = None
    nome_filho: str
    turma_filho: Optional[str] = None
    mensalidade_paga: bool = False
    observacoes: Optional[str] = None

class PaisUpdate(BaseModel):
    nome: Optional[str] = None
    telefone: Optional[str] = None
    email: Optional[str] = None
    nome_filho: Optional[str] = None
    turma_filho: Optional[str] = None
    mensalidade_paga: Optional[bool] = None
    observacoes: Optional[str] = None

class PaisOut(BaseModel):
    id: int
    nome: str
    telefone: str
    email: Optional[str] = None
    nome_filho: str
    turma_filho: Optional[str] = None
    mensalidade_paga: bool
    observacoes: Optional[str] = None
    dominio: str
    
    class Config:
        from_attributes = True

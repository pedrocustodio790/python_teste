from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Pais(Base):
    __tablename__ = "pais"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String, nullable=False)
    telefone = Column(String, nullable=False)
    email = Column(String, nullable=True)
    nome_filho = Column(String, nullable=False)
    turma_filho = Column(String, nullable=True)
    mensalidade_paga = Column(Boolean, default=False)
    observacoes = Column(String, nullable=True)
    
    # Domínio (escola) - mesma lógica do Java
    dominio = Column(String, nullable=False)

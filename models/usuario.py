from sqlalchemy import Column, Integer, String
from database import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, nullable=False)
    senha = Column(String, nullable=False)
    nome = Column(String, nullable=True)

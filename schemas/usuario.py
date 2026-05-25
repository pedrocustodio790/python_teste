from pydantic import BaseModel
from typing import Optional

class UsuarioOut(BaseModel):
    id: int
    email: str
    nome: Optional[str] = None
    class Config:
        from_attributes = True

class UsuarioCreate(BaseModel):
    email: str
    senha: str
    nome: Optional[str] = None

class LoginDTO(BaseModel):
    email: str
    senha: str

class LoginOut(BaseModel):
    token: str
    usuario: UsuarioOut

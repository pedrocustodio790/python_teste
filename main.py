from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, Base
from routes import auth, pais

# Criar tabelas no banco
Base.metadata.create_all(bind=engine)

app = FastAPI(title="StockBot API - Escola", version="2.0.0")

# CORS (para o frontend acessar)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Rotas
app.include_router(auth.router)
app.include_router(pais.router)

@app.get("/")
def home():
    return {
        "api": "StockBot - Escola",
        "versao": "2.0.0",
        "endpoints": {
            "auth": "/api/auth",
            "pais": "/api/pais",
            "docs": "/docs"
        }
    }

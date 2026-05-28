from fastapi import APIRouter, Depends
from models import Usuario
from dependecies import gerar_sessao

auth_router = APIRouter(prefix="/auth", tags=["Auth"])

@auth_router.get("/")
async def home():
    return {"mensagem": "teste"}

@auth_router.post("/created")
async def create(nome: str, email: str, senha: str, session = Depends(gerar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==email).first()
    if usuario:
        return {"mensagem": "Essa email já está em uso"}
    else:
        novo_usuario = Usuario(nome, email, senha)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": "Conta criada com sucesso"}

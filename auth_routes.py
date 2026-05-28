from fastapi import APIRouter, Depends, HTTPException
from models import Usuario
from dependecies import gerar_sessao
from security import bcrypt_context
from schemas import UsuarioSchema
from sqlalchemy.orm import Session

auth_router = APIRouter(prefix="/auth", tags=["Auth"])

@auth_router.get("/")
async def home():
    return {"mensagem": "teste"}

@auth_router.post("/created")
async def create(usuario_schema: UsuarioSchema, session: Session = Depends(gerar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==usuario_schema.email).first()
    if usuario:
        raise HTTPException(status_code=400, detail="Este email já pertence a um usuário")
    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(usuario_schema.nome, usuario_schema.email, senha_criptografada, usuario_schema.ativo, usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": "Conta criada com sucesso"}

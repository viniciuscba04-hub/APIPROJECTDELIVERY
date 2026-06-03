from fastapi import APIRouter, Depends, HTTPException
from models import Usuario
from dependecies import gerar_sessao, verificar_token_refresh
from security import bcrypt_context, SECRET_KEY, ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES
from schemas import UsuarioSchema, LoginSchema
from sqlalchemy.orm import Session
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi.security import OAuth2PasswordRequestForm

auth_router = APIRouter(prefix="/auth", tags=["Auth"])

def create_token(id_user, duracao_token=timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
    data_expiracao = datetime.now(timezone.utc) + duracao_token
    dic_info = {"sub": str(id_user), "exp": data_expiracao}
    jwt_codificado = jwt.encode(dic_info, SECRET_KEY, ALGORITHM)
    return jwt_codificado

def autenticar_user(email, senha, session):
    usuario = session.query(Usuario).filter(Usuario.email==email).first()
    if not usuario:
        return False
    elif not bcrypt_context.verify(senha, usuario.senha):
        return False
    return usuario

@auth_router.get("/")
async def home():
    return {"mensagem": "teste"}

@auth_router.post("/created")
async def create_user(usuario_schema: UsuarioSchema, session: Session = Depends(gerar_sessao)):
    usuario = session.query(Usuario).filter(Usuario.email==usuario_schema.email).first()
    if usuario:
        raise HTTPException(status_code=400, detail="Este email já pertence a um usuário")
    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(usuario_schema.nome, usuario_schema.email, senha_criptografada, usuario_schema.ativo, usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {"mensagem": "Conta criada com sucesso"}

@auth_router.post("/login")
async def login_user(login_schema: LoginSchema, session: Session = Depends(gerar_sessao)):
    usuario = autenticar_user(login_schema.email, login_schema.senha, session)
    if not usuario:
        raise HTTPException(status_code=400, detail="Você não é cadastrado ou as credenciais estão invalidas")
    else:
        access_token = create_token(usuario.id)
        refresh_token = create_token(usuario.id, duracao_token=timedelta(days=7))
        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "Bearer"
        }

@auth_router.post("/login-form")
async def login_form(oauth2_form: OAuth2PasswordRequestForm = Depends(), session: Session = Depends(gerar_sessao)):
    usuario = autenticar_user(oauth2_form.username, oauth2_form.password, session)
    if not usuario:
        raise HTTPException(status_code=400, detail="Você não é cadastrado ou as credenciais estão invalidas")
    else:
        access_token = create_token(usuario.id)
        return {
            "access_token": access_token,
            "token_type": "Bearer"
        }

@auth_router.get("/refresh")
async def use_refresh_token(usuario: Usuario = Depends(verificar_token_refresh)):
    access_token = create_token(usuario.id)
    return {
            "access_token": access_token,
            "token_type": "Bearer"
        }
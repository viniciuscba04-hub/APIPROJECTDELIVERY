from fastapi import APIRouter, Depends
from dependecies import gerar_sessao
from schemas import OrderSchema
from sqlalchemy.orm import Session
from models import Pedido

order_router = APIRouter(prefix="/order", tags=["Order"])

@order_router.get("/")
async def orders():
    return {"mensagem": "Aqui é pedidos"}

@order_router.post("/createorder")
async def order_create(order_schema: OrderSchema, session: Session = Depends(gerar_sessao)):
    novo_pedido = Pedido(usuario=order_schema.usuario_id)
    session.add(novo_pedido)
    session.commit()
    return {"mensagem": "Você criou um novo pedido"}
from fastapi import APIRouter, Depends, HTTPException
from dependecies import gerar_sessao
from schemas import OrderSchema, AdicionarSchema
from sqlalchemy.orm import Session
from models import Pedido, Usuario, ItemPedido
from auth_routes import verificar_token_refresh

order_router = APIRouter(prefix="/order", tags=["Order"], dependencies=[Depends(verificar_token_refresh)])

@order_router.get("/")
async def orders():
    return {"mensagem": "Aqui é pedidos"}

@order_router.post("/createorder")
async def order_create(order_schema: OrderSchema, session: Session = Depends(gerar_sessao)):
    novo_pedido = Pedido(usuario=order_schema.usuario_id)
    session.add(novo_pedido)
    session.commit()
    return {"mensagem": "Você criou um novo pedido"}

@order_router.post("/cancelar/{id_pedido}")
async def cancelar_pedido(id_pedido, session: Session = Depends(gerar_sessao), usuario: Usuario = Depends(verificar_token_refresh)):
    pedido = session.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=401, detail="Pedido não encontrado")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail="Você não tem autorização para fazer isso")
    pedido.status = "CANCELADO"
    session.commit()
    return {
        "mensagem": f"Você cancelou o pedido {pedido.id}",
        "pedido": pedido
    }

@order_router.get("/list")
async def listar(session: Session = Depends(gerar_sessao), usuario: Usuario = Depends(verificar_token_refresh)):
    if not usuario.admin:
        raise HTTPException(status_code=401, detail="Você não tem permissão para acessar")
    else:
        pedido = session.query(Pedido).all()
        return {
            "pedido": pedido
        }
    
@order_router.post("/adicionar/{id_pedido}")
async def adicionar(id_pedido: int, 
                    adicionar_schema: AdicionarSchema, 
                    session: Session = Depends(gerar_sessao), 
                    usuario: Usuario = Depends(verificar_token_refresh)):
    pedido = session.query(Pedido).filter(Pedido.id==id_pedido).first()
    if not pedido:
        raise HTTPException(status_code=400, detail="Pedido não existe")
    if not usuario.admin and usuario.id != pedido.usuario:
        raise HTTPException(status_code=401, detail="Você não tem autorização para fazer isso")
    itempedido = ItemPedido(adicionar_schema.quantidade, 
                            adicionar_schema.sabor, 
                            adicionar_schema.tamanho, 
                            adicionar_schema.preco_unit, 
                            id_pedido)
    session.add(itempedido)
    pedido.calcular_preco()
    session.commit()
    return {
        "mensagem": "item adicionado com sucesso",
        "id_item": itempedido.id,
        "preco_pedido": pedido.preco
    }
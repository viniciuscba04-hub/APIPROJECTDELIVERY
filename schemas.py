from pydantic import BaseModel
from typing import Optional

class UsuarioSchema(BaseModel):
    
    nome: str
    email: str
    senha: str
    ativo: Optional[bool] = True
    admin: Optional[bool] = False

    class Config():
        from_attributes = True

class OrderSchema(BaseModel):

    usuario_id: int

    class Config():
        from_attributes = True

class LoginSchema(BaseModel):

    email: str
    senha: str

    class Config():
        from_attributes = True

class AdicionarSchema(BaseModel):

    quantidade: int
    sabor: str
    tamanho: str
    preco_unit: float

    class Config():
        from_attributes = True
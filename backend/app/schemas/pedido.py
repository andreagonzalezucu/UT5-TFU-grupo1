from pydantic import BaseModel


class ItemPedidoCreate(BaseModel):
    producto_id: int
    cantidad: int


class PedidoCreate(BaseModel):
    items: list[ItemPedidoCreate]
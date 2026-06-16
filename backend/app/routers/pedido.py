from fastapi import (
    APIRouter,
    HTTPException
)

from app.schemas.pedido import (PedidoCreate)
from app.schemas.pago import PagoRequest

from app.services.pedido import (pedido)

router = APIRouter(
    prefix="/pedidos",
    tags=["Pedidos"]
)


@router.get("/")
def obtener_pedidos():

    return pedido.obtener_pedidos()


@router.get("/{pedido_id}")
def obtener_pedido(
    pedido_id: int
):

    pedido = pedido.obtener_pedido(
        pedido_id
    )

    if pedido is None:
        raise HTTPException(
            status_code=404,
            detail="Pedido no encontrado"
        )

    return pedido


@router.post("/")
def crear_pedido(
    pedido: PedidoCreate
):

    try:

        return pedido.crear_pedido(
            pedido.items
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    
@router.patch("/{pedido_id}/pagar")
def pagar_pedido(
    pedido_id: int,
    pago: PagoRequest
):

    try:

        return pedido.pagar_pedido(
            pedido_id,
            pago.metodo_pago
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
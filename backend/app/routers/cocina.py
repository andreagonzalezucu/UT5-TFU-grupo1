from fastapi import (
    APIRouter,
    HTTPException
)

from app.services.cocina import (
    cocina_service
)

router = APIRouter(
    prefix="/cocina",
    tags=["Cocina"]
)


@router.get("/pedidos")
def obtener_pedidos():

    return cocina_service.obtener_pedidos()


@router.patch("/pedidos/{pedido_id}/preparar")
def preparar_pedido(
    pedido_id: int
):

    try:

        return cocina_service.preparar_pedido(
            pedido_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.patch("/pedidos/{pedido_id}/listo")
def marcar_listo(
    pedido_id: int
):

    try:

        return cocina_service.marcar_listo(
            pedido_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
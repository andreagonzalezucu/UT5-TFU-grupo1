from fastapi import APIRouter, HTTPException

from app.schemas.producto import (ProductoCreate)

from app.services.producto import (producto)

router = APIRouter(
    prefix="/productos",
    tags=["Productos"]
)


@router.get("/")
def obtener_productos():

    return producto.obtener_productos()


@router.post("/")
def crear_producto(
    producto: ProductoCreate
):

    try:
        return producto.crear_producto(
            producto.nombre,
            producto.precio
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
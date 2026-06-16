from fastapi import FastAPI
from app.routers.producto import (router as producto_router)
from app.routers.pedido import (router as pedido_router)
from app.routers.cocina import (router as cocina_router)

app = FastAPI()

app.include_router(producto_router)
app.include_router(pedido_router)
app.include_router(cocina_router)

@app.get("/")
def inicio():
    return {"mensaje": "FoodTruck API"}
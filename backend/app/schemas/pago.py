from pydantic import BaseModel


class PagoRequest(BaseModel):
    metodo_pago: str
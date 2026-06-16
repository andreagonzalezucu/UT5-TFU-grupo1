from app.models.pedido import Pedido
from app.services.pago import pago


class PedidoRepository:

    def __init__(self):
        self.pedidos = []
        self.next_id = 1

    def guardar(
        self,
        items,
        total,
        estado
    ):

        pedido = Pedido(
            id=self.next_id,
            items=items,
            total=total,
            estado=estado
        )

        self.pedidos.append(pedido)
        self.next_id += 1

        return pedido

    def obtener_todos(self):
        return self.pedidos

    def obtener_por_id(self, id: int):

        for pedido in self.pedidos:
            if pedido.id == id:
                return pedido

        return None
    
    
def pagar_pedido(
    self,
    pedido_id: int,
    metodo_pago: str
):

    pedido = self.obtener_pedido(pedido_id)

    if pedido is None:
        raise ValueError("Pedido no encontrado")

    if pedido.estado != "PENDIENTE_PAGO":
        raise ValueError(
            "El pedido ya fue pagado"
        )

    respuesta = pago.procesar_pago(
        pedido_id=pedido.id,
        monto=pedido.total,
        metodo_pago=metodo_pago
    )

    if respuesta["estado"] == "APROBADO":

        pedido.estado = "PAGADO"

        return {
            "mensaje": "Pago registrado correctamente",
            "pedido_id": pedido.id,
            "estado": pedido.estado,
            "transaccion_id": respuesta["transaccion_id"]
        }

    raise ValueError(
        "El sistema de pagos rechazó la transacción"
    )

pedido = PedidoRepository()
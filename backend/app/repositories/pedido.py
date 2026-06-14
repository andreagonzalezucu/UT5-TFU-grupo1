from app.models.pedido import Pedido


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


pedido_repository = PedidoRepository()
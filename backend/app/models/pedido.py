class Pedido:

    def __init__(
        self,
        id: int,
        items: list,
        total: float,
        estado: str
    ):
        self.id = id
        self.items = items
        self.total = total
        self.estado = estado
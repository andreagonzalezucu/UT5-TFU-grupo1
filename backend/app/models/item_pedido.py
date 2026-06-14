class ItemPedido:

    def __init__(
        self,
        producto_id: int,
        nombre_producto: str,
        cantidad: int,
        subtotal: float
    ):
        self.producto_id = producto_id
        self.nombre_producto = nombre_producto
        self.cantidad = cantidad
        self.subtotal = subtotal
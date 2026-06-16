from app.services.pedido import pedido


class CocinaService:

    def obtener_pedidos(self):

        pedidos = pedido.obtener_pedidos()

        return [
            pedido
            for pedido in pedidos
            if pedido.estado in [
                "PAGADO",
                "EN_PREPARACION"
            ]
        ]

    def preparar_pedido(
        self,
        pedido_id: int
    ):

        pedido = pedido.obtener_pedido(
            pedido_id
        )

        if pedido is None:
            raise ValueError(
                "Pedido no encontrado"
            )

        if pedido.estado != "PAGADO":
            raise ValueError(
                "Solo pueden prepararse pedidos pagados"
            )

        pedido.estado = "EN_PREPARACION"

        return pedido

    def marcar_listo(
        self,
        pedido_id: int
    ):

        pedido = pedido.obtener_pedido(
            pedido_id
        )

        if pedido is None:
            raise ValueError(
                "Pedido no encontrado"
            )

        if pedido.estado != "EN_PREPARACION":
            raise ValueError(
                "El pedido no está en preparación"
            )

        pedido.estado = "LISTO"

        return pedido


cocina_service = CocinaService()
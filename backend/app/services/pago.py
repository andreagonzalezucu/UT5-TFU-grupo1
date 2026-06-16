# Simulación de envio de pago
class Pago:

    def procesar_pago(
        self,
        pedido_id: int,
        monto: float,
        metodo_pago: str
    ):

        print(
            f"Enviando pago del pedido {pedido_id} "
            f"al sistema externo..."
        )

        return {
            "transaccion_id": f"TXN-{pedido_id}",
            "estado": "APROBADO"
        }


pago = Pago()
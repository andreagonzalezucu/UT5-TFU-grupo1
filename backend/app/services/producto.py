from app.repositories.producto import producto


class ProductoService:

    def obtener_productos(self):
        return producto.obtener_todos()

    def crear_producto(self, nombre: str, precio: float):

        if precio <= 0:
            raise ValueError(
                "El precio debe ser mayor a cero"
            )

        return producto.guardar(
            nombre,
            precio
        )


producto = ProductoService()
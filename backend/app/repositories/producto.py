from app.models.producto import Producto


class ProductoRepository:

    def __init__(self):
        self.productos = []
        self.next_id = 1

    def obtener_todos(self):
        return self.productos

    def obtener_por_id(self, id: int):
        for producto in self.productos:
            if producto.id == id:
                return producto
        return None

    def guardar(self, nombre: str, precio: float):

        producto = Producto(
            id=self.next_id,
            nombre=nombre,
            precio=precio
        )

        self.productos.append(producto)
        self.next_id += 1

        return producto


producto = ProductoRepository()
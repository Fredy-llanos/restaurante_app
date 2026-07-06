class Restaurante:
    """Clase de servicio que administra los productos del restaurante."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []

    def agregar_producto(self, producto):
        """Agrega productos como platillos o bebidas a una lista."""
        self.productos.append(producto)

    def mostrar_menu(self):
        """Recorre la lista y aplica polimorfismo con mostrar_informacion()."""
        print(f"\nMENÚ DEL RESTAURANTE: {self.nombre}")
        print("-" * 60)

        for producto in self.productos:
            print(producto.mostrar_informacion())

        print("-" * 60)

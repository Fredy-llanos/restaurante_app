from modelos.producto import Producto


class Bebida(Producto):
    """Clase hija que representa una bebida del restaurante."""

    def __init__(self, nombre, precio, disponible, tamanio, volumen_ml):
        super().__init__(nombre, precio, disponible)
        self.tamanio = tamanio
        self.volumen_ml = volumen_ml

    def mostrar_informacion(self):
        """Muestra información específica de una bebida."""
        return (
            f"Bebida: {self.nombre} | Precio: ${self.obtener_precio():.2f} | "
            f"Tamaño: {self.tamanio} | Volumen: {self.volumen_ml} ml | "
            f"{self.mostrar_disponibilidad()}"
        )

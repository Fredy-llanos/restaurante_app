from modelos.producto import Producto


class Platillo(Producto):
    """Clase hija que representa un platillo del restaurante."""

    def __init__(self, nombre, precio, disponible, calorias, tiempo_preparacion):
        super().__init__(nombre, precio, disponible)
        self.calorias = calorias
        self.tiempo_preparacion = tiempo_preparacion

    def mostrar_informacion(self):
        """Muestra información específica de un platillo."""
        return (
            f"Platillo: {self.nombre} | Precio: ${self.obtener_precio():.2f} | "
            f"Calorías: {self.calorias} kcal | Tiempo: {self.tiempo_preparacion} min | "
            f"{self.mostrar_disponibilidad()}"
        )

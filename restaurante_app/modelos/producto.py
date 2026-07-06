class Producto:
    """Clase padre que representa un producto general del restaurante."""

    def __init__(self, nombre, precio, disponible=True):
        self.nombre = nombre
        self.__precio = 0
        self.disponible = disponible
        self.cambiar_precio(precio)

    def obtener_precio(self):
        """Devuelve el precio del producto."""
        return self.__precio

    def cambiar_precio(self, nuevo_precio):
        """Cambia el precio si el valor es válido."""
        if nuevo_precio <= 0:
            print(f"El precio de {self.nombre} no puede ser negativo o cero.")
            return
        self.__precio = nuevo_precio

    def mostrar_disponibilidad(self):
        """Indica si el producto está disponible."""
        if self.disponible:
            return "Disponible"
        return "No disponible"

    def mostrar_informacion(self):
        """Método general que será sobrescrito por las clases hijas."""
        return f"Producto: {self.nombre} | Precio: ${self.__precio:.2f} | {self.mostrar_disponibilidad()}"

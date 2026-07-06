from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


# Punto de inicio del programa
restaurante = Restaurante("Sabores de Casa")

# Creación de objetos de tipo Platillo
platillo_1 = Platillo("Arroz con pollo", 3.50, True, 650, 20)
platillo_2 = Platillo("Encebollado", 4.00, True, 500, 15)

# Creación de objetos de tipo Bebida
bebida_1 = Bebida("Jugo natural", 1.25, True, "Mediano", 350)
bebida_2 = Bebida("Agua embotellada", 0.75, True, "Pequeña", 500)

# Ejemplo de encapsulación: cambiar precio con método, no directamente
bebida_1.cambiar_precio(1.50)

# Agregar los productos al restaurante
restaurante.agregar_producto(platillo_1)
restaurante.agregar_producto(platillo_2)
restaurante.agregar_producto(bebida_1)
restaurante.agregar_producto(bebida_2)

# Mostrar menú usando polimorfismo
restaurante.mostrar_menu()

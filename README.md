# Proyecto restaurante_app

**Nombre del estudiante:** Fredy Rodrigo LLanos Verdezoto

## Descripción del sistema

Este proyecto representa un sistema sencillo de restaurante desarrollado en Python aplicando Programación Orientada a Objetos. El sistema permite crear productos del restaurante, dividirlos en platillos y bebidas, agregarlos a una lista administrada por la clase Restaurante y mostrar su información en consola.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   ├── platillo.py
│   └── bebida.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
└── main.py
README.md
```

## Relación de herencia aplicada

La clase padre es **Producto**, ya que contiene los atributos comunes para todos los productos del restaurante, como nombre, precio y disponibilidad.

Las clases hijas son:

- **Platillo**, que hereda de Producto y agrega atributos propios como calorías y tiempo de preparación.
- **Bebida**, que hereda de Producto y agrega atributos propios como tamaño y volumen en mililitros.

## Encapsulación

El atributo encapsulado es `__precio`, ubicado en la clase Producto. Este atributo no se modifica directamente desde fuera de la clase. Para acceder a él se utiliza el método `obtener_precio()` y para modificarlo se usa `cambiar_precio()`, que valida que el precio no sea negativo ni igual a cero.

## Polimorfismo

El polimorfismo se demuestra mediante el método `mostrar_informacion()`. Este método existe en la clase padre Producto, pero también se sobrescribe en las clases Platillo y Bebida. Al recorrer la lista de productos desde la clase Restaurante, cada objeto muestra su información de manera diferente según su tipo.

## Ejecución del programa

Para ejecutar el programa se debe abrir la terminal dentro de la carpeta `restaurante_app` y escribir:

```bash
python main.py
```

## Reflexión final

Aplicar los principios de la Programación Orientada a Objetos permite organizar mejor un proyecto en Python. La herencia ayuda a reutilizar atributos y métodos comunes, la encapsulación protege la información importante y el polimorfismo permite que diferentes clases tengan comportamientos propios usando un mismo método. Esto hace que el código sea más claro, ordenado y fácil de mantener.

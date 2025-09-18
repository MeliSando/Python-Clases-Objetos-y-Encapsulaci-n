class Producto:
    def __init__(self, nombre, precio):
        self._nombre = nombre
        # Validamos el precio antes de asignarlo
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = precio

    # Los métodos para acceder y modificar vendrán en la siguiente sección
    
"""Un ejemplo de encapsulamiento con validación en el constructor. Aquí, el atributo _precio se valida para asegurarse de que no sea negativo al momento de la creación del objeto."""
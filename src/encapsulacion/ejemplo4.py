class Vehiculo:
    def __init__(self, marca, modelo):
        self._marca = marca      # Protegido (convención)
        self.__modelo = modelo   # Privado (name mangling)

class Coche(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self._puertas = puertas

    def info(self):
        # Podemos acceder a _marca (protegido)
        print(f"Marca: {self._marca}")

        # Esto generará un AttributeError
        try:
            print(f"Modelo: {self.__modelo}")
        except AttributeError:
            print("No se puede acceder a __modelo desde la subclase")
            
"""En los atributos privados vs protegidos, los atributos protegidos (con un solo guion bajo) pueden ser accedidos por las subclases, mientras que los atributos privados (con doble guion bajo) no pueden ser accedidos directamente desde las subclases debido al name mangling."""
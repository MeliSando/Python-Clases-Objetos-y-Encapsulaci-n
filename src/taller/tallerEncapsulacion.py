class CuentaBancaria:
    def __init__(self, titular, saldo=0.0):
        self._titular = titular
        self._saldo = saldo

    # Propiedad titular (solo lectura)
    @property
    def titular(self):
        return self._titular

    # Propiedad saldo (lectura y escritura con validación)
    @property
    def saldo(self):
        return self._saldo

    @saldo.setter
    def saldo(self, valor):
        if valor < 0:
            raise ValueError("El saldo no puede ser negativo")
        self._saldo = valor

    # Método para depositar dinero
    def depositar(self, cantidad):
        if cantidad > 0:
            self._saldo += cantidad
            return True
        return False

    # Método para retirar dinero
    def retirar(self, cantidad):
        if 0 < cantidad <= self._saldo:
            self._saldo -= cantidad
            return True
        return False


# Prueba de la clase CuentaBancaria
def main():
    cuenta = CuentaBancaria("Juan Pérez", 100)

    print("=== Información inicial ===")
    print(f"Titular: {cuenta.titular}")
    print(f"Saldo: {cuenta.saldo}\n")

    print("=== Depósito de 50 ===")
    print("Operación exitosa:", cuenta.depositar(50))
    print("Saldo actual:", cuenta.saldo, "\n")

    print("=== Intento de depósito inválido (-20) ===")
    print("Operación exitosa:", cuenta.depositar(-20))
    print("Saldo actual:", cuenta.saldo, "\n")

    print("=== Retiro de 80 ===")
    print("Operación exitosa:", cuenta.retirar(80))
    print("Saldo actual:", cuenta.saldo, "\n")

    print("=== Intento de retiro mayor al saldo (200) ===")
    print("Operación exitosa:", cuenta.retirar(200))
    print("Saldo actual:", cuenta.saldo, "\n")

    print("=== Intento de establecer saldo negativo ===")
    try:
        cuenta.saldo = -100
    except ValueError as e:
        print("Error:", e)


if __name__ == "__main__":
    main()
"""En este ejercicio se implementa la clase CuentaBancaria aplicando el principio de encapsulación.
Los atributos _titular y _saldo son privados, y se accede a ellos mediante propiedades (@property).
El titular es de solo lectura.
El saldo se puede leer y modificar, pero con la restricción de que nunca puede ser negativo.
Además, la clase incluye métodos para realizar operaciones:
depositar(cantidad) → incrementa el saldo solo si la cantidad es positiva.
retirar(cantidad) → descuenta dinero solo si hay suficiente saldo disponible.
La función main() prueba la clase creando una cuenta, realizando depósitos, retiros y validando las restricciones del saldo."""
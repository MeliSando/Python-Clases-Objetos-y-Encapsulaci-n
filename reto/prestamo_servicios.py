# prestamos_poo.py

from datetime import datetime

# -------------------------------
# Clase Equipo
# -------------------------------
class Equipo:
    def __init__(self, nombre, categoria):
        self.nombre = nombre
        self.categoria = categoria
        self.estado = "Disponible"
        self.historial = []  # lista de tuplas (usuario, fecha)

    def prestar(self, usuario, fecha):
        if self.estado == "Disponible":
            self.estado = "Prestado"
            self.historial.append((usuario, fecha))
            return True
        return False

    def devolver(self):
        if self.estado == "Prestado":
            self.estado = "Disponible"
            return True
        return False


# -------------------------------
# Clase Usuario
# -------------------------------
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre


# -------------------------------
# Clase SistemaPrestamos
# -------------------------------
class SistemaPrestamos:
    categorias = ("Computadores", "Cámaras", "Accesorios")
    estados = ("Disponible", "Prestado")

    def __init__(self):
        self.equipos = []   # lista de objetos Equipo
        self.usuarios = []  # lista de objetos Usuario

    # ---------------- Métodos de usuarios ----------------
    def registrar_usuario(self, nombre):
        if not any(u.nombre == nombre for u in self.usuarios):
            self.usuarios.append(Usuario(nombre))
            print(f"Usuario '{nombre}' registrado correctamente.")
        else:
            print("El usuario ya está registrado.")

    # ---------------- Métodos de equipos ----------------
    def registrar_equipo(self, nombre, categoria):
        if categoria not in SistemaPrestamos.categorias:
            print("Categoría no válida.")
            return
        if any(e.nombre == nombre for e in self.equipos):
            print("El equipo ya existe.")
            return
        self.equipos.append(Equipo(nombre, categoria))
        print(f"Equipo '{nombre}' registrado correctamente.")

    def listar_equipos(self, disponibles=True):
        print("\nEquipos disponibles:" if disponibles else "\nEquipos prestados:")
        encontrados = False
        for equipo in self.equipos:
            if disponibles and equipo.estado == "Disponible":
                print(f"- {equipo.nombre} ({equipo.categoria})")
                encontrados = True
            elif not disponibles and equipo.estado == "Prestado":
                ultimo = equipo.historial[-1]
                print(f"- {equipo.nombre} prestado a {ultimo[0]} el {ultimo[1]}")
                encontrados = True
        if not encontrados:
            print("No hay resultados.")

    def eliminar_equipo(self, nombre):
        for equipo in self.equipos:
            if equipo.nombre == nombre:
                if equipo.estado == "Prestado":
                    print("No se puede eliminar un equipo que está prestado.")
                    return
                self.equipos.remove(equipo)
                print(f"Equipo '{nombre}' eliminado correctamente.")
                return
        print("Equipo no encontrado.")

    # ---------------- Métodos de préstamos ----------------
    def prestar_equipo(self, nombre_equipo, nombre_usuario, fecha):
        equipo = next((e for e in self.equipos if e.nombre == nombre_equipo), None)
        usuario = next((u for u in self.usuarios if u.nombre == nombre_usuario), None)

        if not equipo:
            print("Equipo no registrado.")
            return
        if not usuario:
            print("Usuario no registrado.")
            return

        if equipo.prestar(usuario.nombre, fecha):
            print(f"Equipo '{equipo.nombre}' prestado a {usuario.nombre}.")
        else:
            print("El equipo no está disponible.")

    def devolver_equipo(self, nombre_equipo):
        equipo = next((e for e in self.equipos if e.nombre == nombre_equipo), None)
        if not equipo:
            print("Equipo no encontrado.")
            return
        if equipo.devolver():
            print(f"Equipo '{equipo.nombre}' devuelto correctamente.")
        else:
            print("El equipo no estaba prestado.")

    def ver_historial(self):
        print("\n--- HISTORIAL DE PRÉSTAMOS ---")
        for equipo in self.equipos:
            print(f"\n{equipo.nombre} ({equipo.categoria})")
            if equipo.historial:
                for usuario, fecha in equipo.historial:
                    print(f"  - {usuario} | {fecha}")
            else:
                print("  Sin préstamos registrados.")


# -------------------------------
# Menú interactivo
# -------------------------------
def menu():
    sistema = SistemaPrestamos()
    # Equipos iniciales
    sistema.registrar_equipo("Laptop Dell", "Computadores")
    sistema.registrar_equipo("Cámara Canon", "Cámaras")
    sistema.registrar_equipo("Proyector Epson", "Accesorios")

    while True:
        print("\n--- SISTEMA DE PRÉSTAMOS ---")
        print("1. Registrar equipo")
        print("2. Registrar usuario")
        print("3. Ver equipos disponibles")
        print("4. Ver equipos prestados")
        print("5. Prestar equipo")
        print("6. Devolver equipo")
        print("7. Eliminar equipo")
        print("8. Ver historial de préstamos")
        print("9. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre = input("Ingrese el nombre del equipo: ")
            print("Categorías:", SistemaPrestamos.categorias)
            categoria = input("Seleccione la categoría: ")
            sistema.registrar_equipo(nombre, categoria)
        elif opcion == "2":
            nombre = input("Ingrese el nombre del usuario: ")
            sistema.registrar_usuario(nombre)
        elif opcion == "3":
            sistema.listar_equipos(disponibles=True)
        elif opcion == "4":
            sistema.listar_equipos(disponibles=False)
        elif opcion == "5":
            equipo = input("Ingrese el nombre del equipo: ")
            usuario = input("Ingrese el nombre del usuario: ")
            fecha = input("Ingrese la fecha (YYYY-MM-DD): ")
            sistema.prestar_equipo(equipo, usuario, fecha)
        elif opcion == "6":
            equipo = input("Ingrese el nombre del equipo a devolver: ")
            sistema.devolver_equipo(equipo)
        elif opcion == "7":
            nombre = input("Ingrese el nombre del equipo a eliminar: ")
            sistema.eliminar_equipo(nombre)
        elif opcion == "8":
            sistema.ver_historial()
        elif opcion == "9":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")


# Ejecutar el sistema
if __name__ == "__main__":
    menu()

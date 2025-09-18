## 📂 Contenido

1. **Taller 1 - Clases y Objetos**  
   Clase `Libro` con atributos y métodos para gestionar información de una biblioteca.  

2. **Taller 2 - Encapsulación**  
   Clase `CuentaBancaria` con atributos privados y propiedades para acceso controlado.  

3. **Reto Final - Sistema de Préstamos de Equipos**  
   Proyecto completo aplicando POO con varias clases que simulan la gestión de equipos en préstamo.  

---

## 🔹 Taller 1: Clases y Objetos

### ✨ Diseño
Se creó la clase **`Libro`** con los siguientes atributos:
- `titulo`
- `autor`
- `paginas`
- `disponible` (booleano)

Y métodos principales:
- `prestar()`
- `devolver()`
- `informacion()`

### ▶️ Ejemplo de ejecución
```text
=== Información inicial de los libros ===
Título: Don Quijote de la Mancha
Autor: Miguel de Cervantes
Páginas: 863
Disponible: Sí

Título: Cien años de soledad
Autor: Gabriel García Márquez
Páginas: 471
Disponible: Sí

=== Préstamo de libros ===
El libro 'Don Quijote de la Mancha' ha sido prestado.
El libro 'Cien años de soledad' ha sido prestado.

=== Intento de préstamo de libros ya prestados ===
El libro 'Don Quijote de la Mancha' no está disponible.

=== Devolución de libros ===
El libro 'Don Quijote de la Mancha' ha sido devuelto.

🔹 Taller 2: Encapsulación
✨ Diseño
Se implementó la clase CuentaBancaria con:

Atributos privados _titular y _saldo.

Propiedades:

titular: solo lectura.

saldo: lectura y escritura con validación (no permite saldo negativo).

Métodos:

depositar(cantidad)

retirar(cantidad)

▶️ Ejemplo de ejecución
text
Copiar código
Titular: Juan Pérez
Saldo inicial: 1000

Depósito de 500 exitoso
Saldo actual: 1500

Retiro de 2000 no permitido (fondos insuficientes)
Saldo actual: 1500

Retiro de 300 exitoso
Saldo actual: 1200

🔹 Reto Final: Sistema de Préstamos de Equipos
✨ Diseño de Clases
Usuario → Representa a las personas que realizan préstamos.

Equipo → Representa los equipos con estado de disponibilidad.

Prestamo → Relaciona un usuario con un equipo prestado.

SistemaPrestamos → Gestiona usuarios, equipos y préstamos activos.

Se aplicó POO con encapsulación, modularidad y control de estados.

▶️ Ejemplo de ejecución
text
Copiar código
✅ Préstamo realizado con éxito
Equipo: Portátil Dell - Prestado a: Ana
✅ Equipo devuelto
📌 Reflexión Personal
Durante el desarrollo de estos talleres y el reto final:

Aprendizajes clave:
Al principio me costaba entender las clases y la POO, pero con los talleres fui aprendiendo paso a paso. Con el ejercicio del Libro vi cómo organizar mejor la información, y con la Cuenta Bancaria entendí la importancia de proteger los datos.

En el reto final del Sistema de Préstamos, aunque al inicio me confundí, descubrí que dividir el programa en clases lo hacía más claro y fácil de manejar.

Siento que todavía me falta practicar, pero ahora tengo más confianza y sé que la POO me ayudará a hacer programas más ordenados y completos.


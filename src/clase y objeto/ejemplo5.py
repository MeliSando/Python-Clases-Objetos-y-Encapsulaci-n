# Creamos un objeto Persona
ana = Persona("Ana García", 28)

# Python internamente hace algo equivalente a:
# Persona.__init__(ana, "Ana García", 28)

"""El parametro self en el método __init__ se refiere a la instancia que se está creando."""
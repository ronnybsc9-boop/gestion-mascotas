# Clase Mascota - Programacion Orientada a Objetos
# Define los datos (atributos) y acciones (metodos) de una mascota

class Mascota:
    # Constructor para asignar los datos iniciales de la mascota
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    # Metodo para mostrar la informacion de la mascota
    def mostrar_informacion(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Edad:", self.edad)

    # Metodo para simular el sonido de la mascota
    def hacer_sonido(self):
        especie_min = self.especie.lower()
        if "perro" in especie_min or "pitbull" in especie_min:
            print(self.nombre, "dice: ¡Guau, guau!")
        elif "gato" in especie_min:
            print(self.nombre, "dice: ¡Miau!")
        else:
            print(self.nombre, "hace un sonido.")
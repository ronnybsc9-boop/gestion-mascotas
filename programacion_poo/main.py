# Programa principal - Programacion Orientada a Objetos
# Importamos la clase Mascota desde el archivo mascota.py
from mascota import Mascota

# Creamos dos objetos de la clase Mascota
mascota1 = Mascota("Ares", "Perro (Pitbull)", "4 meses")
mascota2 = Mascota("Luna", "Gato", "2 años")

# Mostramos la informacion y el sonido de la primera mascota
print("=== Mascota 1 ===")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

print()

# Mostramos la informacion y el sonido de la segunda mascota
print("=== Mascota 2 ===")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
# Programa de gestion de mascotas - Programacion Tradicional
# En este archivo solo se usan variables y funciones (sin clases ni objetos)

def registrar_mascota():
    # Si se presiona Enter sin escribir, se usan los datos de Ares por defecto
    nombre = input("Ingrese el nombre de la mascota (Enter para Ares): ") or "Ares"
    especie = input("Ingrese la especie (Enter para Perro Pitbull): ") or "Perro (Pitbull)"
    edad = input("Ingrese la edad (Enter para 4 meses): ") or "4 meses"
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    # Mostramos los datos guardados en pantalla
    print("\n--- Datos de la Mascota ---")
    print("Nombre:", nombre)
    print("Especie:", especie)
    print("Edad:", edad)

# Programa principal
print("=== Registro de Mascotas (Tradicional) ===")
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)
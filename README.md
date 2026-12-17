# Sistema de Gestión de Mascotas

Proyecto desarrollado en Python para comparar la **Programación Tradicional** y la **Programación Orientada a Objetos (POO)**.

**Estudiante:** Ronny Yalama

## Estructura del proyecto
- `programacion_tradicional/tradicional.py`: Implementa el registro y visualización de una mascota usando únicamente variables, funciones y entrada por teclado.
- `programacion_poo/mascota.py`: Define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, además de los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `programacion_poo/main.py`: Importa la clase `Mascota` y crea dos objetos de ejemplo (`Ares` y `Luna`) para mostrar sus datos y sonidos.

## Reflexión: Tradicional vs. POO
En la programación tradicional el código se organiza en funciones independientes y los datos se pasan entre ellas mediante parámetros y retornos, lo cual resulta sencillo para programas pequeños. En cambio, en la Programación Orientada a Objetos (POO) los datos y las acciones se agrupan dentro de una misma clase (`Mascota`), permitiendo crear múltiples objetos con la misma estructura y haciendo el código más ordenado, reutilizable y fácil de ampliar.
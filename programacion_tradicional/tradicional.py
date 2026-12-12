# Programa de gestión de mascotas - Programación Tradicional
# Este programa utiliza variables y funciones, sin clases ni objetos.

def registrar_mascota():
    """Solicita por teclado los datos de una mascota y los devuelve."""
    print("\n--- Registro de mascota ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    # Validar que la edad sea un número entero no negativo.
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota: "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Por favor, ingrese una edad válida.")

    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    """Muestra de forma organizada los datos registrados."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")


def main():
    # Registrar y mostrar la información de una mascota.
    nombre, especie, edad = registrar_mascota()
    mostrar_informacion(nombre, especie, edad)


# Ejecutar el programa principal.
if __name__ == "__main__":
    main()

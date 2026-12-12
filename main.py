# Programa principal de gestión de mascotas con POO.
# Se importa la clase Mascota desde el archivo mascota.py.

from mascota import Mascota


def main():
    # Crear al menos dos objetos de la clase Mascota.
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    # Ejecutar los métodos de cada objeto.
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()


# Iniciar el programa.
if __name__ == "__main__":
    main()

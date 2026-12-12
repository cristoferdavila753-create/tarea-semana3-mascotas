# Clase Mascota para aplicar Programación Orientada a Objetos.

class Mascota:
    """Representa una mascota con sus datos y comportamientos."""

    def __init__(self, nombre, especie, edad):
        # Atributos de cada objeto.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre:  {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad:    {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido de acuerdo con la especie."""
        sonidos = {
            "perro": "¡Guau guau!",
            "gato": "¡Miau!",
            "vaca": "¡Muuu!",
            "gallina": "¡Cocorocó!"
        }
        sonido = sonidos.get(self.especie.lower(), "La mascota hace un sonido.")
        print(f"{self.nombre} dice: {sonido}")

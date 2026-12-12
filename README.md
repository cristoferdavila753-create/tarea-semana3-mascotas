# Tarea Semana 3: Programación Tradicional y POO en Python

**Estudiante:** Cristofer Joose Dávila Barba  
**Asignatura:** Programación Orientada a Objetos

## Descripción

Este proyecto compara dos formas de desarrollar un pequeño sistema de gestión de mascotas en Python. En ambos casos se registra y muestra información básica: nombre, especie y edad.

### 1. Programación tradicional

La carpeta `programacion_tradicional` contiene el archivo `tradicional.py`. Este programa utiliza variables y funciones para solicitar los datos de una mascota por teclado y mostrar su información. No utiliza clases ni objetos.

Para ejecutarlo, abre una terminal dentro de la carpeta del proyecto y escribe:

```bash
python programacion_tradicional/tradicional.py
```

### 2. Programación Orientada a Objetos (POO)

La carpeta `programacion_poo` contiene:

- `mascota.py`: define la clase `Mascota`, sus atributos (`nombre`, `especie` y `edad`) y sus métodos (`mostrar_informacion()` y `hacer_sonido()`).
- `main.py`: importa la clase, crea dos objetos y ejecuta sus métodos.

Para ejecutarlo, escribe:

```bash
python programacion_poo/main.py
```

## Reflexión

La programación tradicional permite resolver problemas de manera sencilla mediante variables y funciones. Es útil cuando el programa es pequeño, aunque al crecer puede ser más difícil organizar y mantener la información.

En cambio, la Programación Orientada a Objetos permite agrupar los datos y las acciones relacionadas dentro de una clase. En este ejercicio, la clase `Mascota` funciona como un molde para crear diferentes objetos, cada uno con sus propios atributos. Sus métodos permiten mostrar la información y representar el sonido de cada mascota.

En conclusión, ambos enfoques pueden resolver el mismo problema, pero la POO facilita la organización, reutilización y ampliación del código cuando el proyecto tiene más elementos.

## Estructura del proyecto

```text
tarea_semana3_mascotas/
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

# Sistema Básico de Gestión de Garaje

Aplicación de escritorio desarrollada en **Python con Tkinter** para registrar vehículos dentro de un garaje y visualizar la información en una interfaz gráfica.

---

## Uso del programa:

1. Ingresar la placa del vehículo.
2. Ingresar la marca del vehículo.
3. Ingresar el nombre del propietario.
4. Presionar el botón **Agregar vehículo** para registrar la información.
5. Los vehículos registrados se mostrarán en la tabla.
6. Presionar **Limpiar** para vaciar los campos del formulario.

---

## Objetivo:

Este proyecto fue realizado como parte de una tarea de **Programación Orientada a Objetos**, aplicando una arquitectura modular con las carpetas:

- `modelos`
- `servicios`
- `ui`
- `main.py`

La aplicación permite ingresar los datos de un vehículo, registrarlo en el sistema, visualizar los vehículos guardados en una tabla y limpiar los campos del formulario.

---

## Descripción de cada parte

- **modelos/**
Contiene la clase Vehiculo, que representa los datos de cada vehículo registrado.

- **servicios/**
Contiene la clase GarajeServicio, encargada de la lógica del programa, como agregar vehículos, listarlos y validar datos.

- **ui/**
Contiene la clase AppTkinter, donde se desarrolla la interfaz gráfica con Tkinter.

- **main.py**
Es el archivo principal que inicia la aplicación.

- **build/, dist/ y .spec**
Son archivos y carpetas generados al compilar el programa con PyInstaller para crear el ejecutable.

## Funcionalidades

- Registrar vehículos en el sistema
- Visualizar los vehículos registrados en una tabla
- Limpiar los campos del formulario
- Validar que no existan campos vacíos
- Evitar registrar placas duplicadas

---

## Requisitos

Para ejecutar este proyecto se necesita:

Python instalado

Tkinter disponible en Python

Visual Studio Code o cualquier editor compatible

---

## Cómo ejecutar el programa

- **Opción 1: ejecutar desde Python**

Ubícarse en la carpeta del proyecto y ejecutar:

python main.py

Esto abrirá la interfaz gráfica del sistema de garaje.

- **Opción 2: generar el archivo ejecutable**

Si deseas crear el archivo ejecutable (.exe), usa este comando:

pyinstaller --clean --noconsole --onefile --name DemoTkinter main.py

Después de eso, el ejecutable se genera en la carpeta dist.

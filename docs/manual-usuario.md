# Manual de Usuario - Sistema de Control de Notas

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Google Colab](https://img.shields.io/badge/Google%20Colab-Notebook-orange)
![Estado](https://img.shields.io/badge/Estado-Funcional-brightgreen)

## Tabla de contenido

1. [Descripción del programa](#1-descripción-del-programa)
2. [Requisitos](#2-requisitos)
3. [Instrucciones de ejecución](#3-instrucciones-de-ejecución)
4. [Explicación de las funcionalidades](#4-explicación-de-las-funcionalidades)
5. [Ejemplos de utilización](#5-ejemplos-de-utilización)
6. [Capturas del funcionamiento](#6-capturas-del-funcionamiento)
7. [Solución de problemas](#7-solución-de-problemas)

---

## 1. Descripción del programa

El **Sistema de Control de Notas** es un programa en **Python** que funciona por consola mediante un **menú interactivo**. Permite registrar calificaciones de estudiantes, consultarlas y calcular el promedio.

Los datos se guardan en el archivo `datos/registros.txt`, por lo que **no se pierden** al cerrar el programa.

### Funciones disponibles

- Registrar calificaciones.
- Mostrar las calificaciones guardadas.
- Calcular el promedio general.
- Salir del programa.

---

## 2. Requisitos

| Requisito | Detalle |
|---|---|
| Lenguaje | Python 3.x |
| Entorno | Google Colab o consola local |
| Archivo de datos | `datos/registros.txt` |
| Internet | Solo si se usa Google Colab |

---

## 3. Instrucciones de ejecución

### Opción A: Google Colab

1. Abre el cuaderno de Colab: [Abrir cuaderno](https://colab.research.google.com/) *(reemplaza este enlace por el de tu cuaderno)*.
2. Ejecuta las celdas en orden con el botón **Play** o `Shift + Enter`.
3. Cuando aparezca el menú, escribe el número de la opción y presiona **Enter**.

### Opción B: Ejecución local

1. Clona el repositorio:

```bash
git clone https://github.com/TU_USUARIO/control-notas-actividad-20.git
cd control-notas-actividad-20
```

2. Ejecuta el programa:

```bash
python main.py
```

> **Nota:** Si tu sistema usa `python3`, ejecuta `python3 main.py`.

---

## 4. Explicación de las funcionalidades

Al iniciar, el programa muestra este menú:

```text
================================
SISTEMA DE CONTROL DE NOTAS
================================
1. Registrar calificación
2. Mostrar calificaciones
3. Calcular promedio
4. Salir
Seleccione una opción:
```

| Opción | Nombre | Qué hace |
|:---:|---|---|
| **1** | Registrar calificación | Pide nombre, materia y nota, y los guarda en el archivo |
| **2** | Mostrar calificaciones | Muestra todos los registros guardados |
| **3** | Calcular promedio | Calcula el promedio de todas las notas registradas |
| **4** | Salir | Cierra el programa |

### 4.1. Registrar calificación

1. Selecciona la opción **1**.
2. Escribe el **nombre** del estudiante.
3. Escribe la **materia**.
4. Escribe la **nota** (número entre 0 y 100).
5. El programa confirma que el registro fue guardado.

### 4.2. Mostrar calificaciones

Selecciona la opción **2** para ver la lista de todos los registros. Si no hay datos, el programa avisa que no existen registros.

### 4.3. Calcular promedio

Selecciona la opción **3**. El programa suma todas las notas y muestra el promedio con dos decimales.

### 4.4. Salir

Selecciona la opción **4** para terminar. Los datos quedan guardados en `datos/registros.txt`.

---

## 5. Ejemplos de utilización

### Ejemplo 1: Registrar una calificación

```text
Seleccione una opción: 1
Nombre del estudiante: Juan Perez
Materia: Matematica
Nota: 85
Calificación registrada correctamente.
```

### Ejemplo 2: Mostrar calificaciones

```text
Seleccione una opción: 2

--- CALIFICACIONES REGISTRADAS ---
1. Juan Perez - Matematica - 85.0
2. Ana Lopez - Fisica - 92.0
3. Carlos Ruiz - Programacion - 78.0
```

### Ejemplo 3: Calcular promedio

```text
Seleccione una opción: 3
Promedio general: 85.00
```

### Ejemplo 4: Salir

```text
Seleccione una opción: 4
Gracias por usar el sistema. ¡Hasta pronto!
```

---

## 6. Capturas del funcionamiento

### Menú principal

![Menú principal](../img/menu-principal.png)

### Registro de una calificación

![Registro de calificación](../img/registrar-calificacion.png)

### Listado de calificaciones

![Listado de calificaciones](../img/mostrar-calificaciones.png)

### Cálculo del promedio

![Cálculo del promedio](../img/calcular-promedio.png)

---

## 7. Solución de problemas

| Problema | Posible causa | Solución |
|---|---|---|
| No aparece ningún registro | El archivo está vacío o no existe | Registra datos con la opción 1 o revisa `datos/registros.txt` |
| Error al escribir la nota | Se ingresó texto en lugar de un número | Escribe solo números, por ejemplo `85` |
| El programa no encuentra el archivo | La carpeta `datos/` no existe | Crea la carpeta `datos` en el directorio del proyecto |
| Los datos se pierden en Colab | El entorno temporal se reinició | Descarga `registros.txt` y súbelo al repositorio |

---

## Lista de verificación del usuario

- [x] Abrí el programa
- [x] Registré al menos una calificación
- [x] Consulté las calificaciones guardadas
- [x] Calculé el promedio
- [ ] Salí del programa con la opción 4

---

## Enlaces relacionados

- [Volver al README](../README.md)
- [Archivo de datos de ejemplo](../datos/registros.txt)
- [Diagrama UML](../diagramas/diagrama.png)

---

**Autor:** Tu Nombre Completo
**Asignatura:** Actualización Tecnológica (SIS-2420)
**Docente:** Ing. Erwin Saul Serrudo Condori
**Gestión:** II/2026
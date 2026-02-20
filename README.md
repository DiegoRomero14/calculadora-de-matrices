# 🧮 Calculadora de Matrices – Python & Tkinter

Aplicación de escritorio interactiva para realizar operaciones con matrices, desarrollada en Python utilizando Tkinter como framework gráfico.

Este proyecto demuestra la implementación manual de algoritmos fundamentales de álgebra lineal, integrados en una interfaz gráfica funcional y estructurada.

---

## 🚀 Descripción General

La Calculadora de Matrices permite:

- Generar matrices aleatorias
- Realizar operaciones con escalares
- Ejecutar operaciones entre matrices
- Calcular determinante, transpuesta, traza e inversa
- Validar compatibilidad dimensional automáticamente
- Visualizar resultados mediante interfaz gráfica

El objetivo principal fue implementar los algoritmos matemáticos sin depender de librerías externas como NumPy, priorizando comprensión algorítmica y control estructural.

---

## 🧠 Funcionalidades Matemáticas

### 🔹 Operaciones con Escalares
- Suma
- Resta
- Multiplicación
- División

### 🔹 Operaciones entre Matrices
- Suma (A + B)
- Resta (A − B)
- Multiplicación matricial (A · B)
- Producto Hadamard (elemento a elemento)
- División elemento a elemento

### 🔹 Operaciones sobre Matrices Cuadradas
- Determinante (expansión por cofactores)
- Transpuesta
- Traza
- Matriz inversa (método de la adjunta)

---

## 📐 Algoritmos Implementados

### Determinante

Se implementó el método de expansión por cofactores:

$$
\det(A) = \sum_{i=1}^{n} (-1)^{i+j} \, a_{ij} \, \det(M_{ij})
$$

Complejidad temporal (peor caso):  
O(n!)

Se priorizó claridad conceptual sobre optimización computacional.

---

### Matriz Inversa

$$
A^{-1} = \frac{1}{\det(A)} \cdot \text{Adj}(A)
$$

Proceso:
1. Cálculo de la matriz de cofactores.
2. Obtención de la adjunta (transpuesta de cofactores).
3. División por el determinante.
4. Validación de determinante distinto de cero.

---


## Instrucciones de Ejecución

1. Instalar Python 3.10 o superior.
2. Descargar el archivo del proyecto.
3. Abrir una terminal en la carpeta del proyecto.
4. Ejecutar:

python trabajo.py

---

## 🏗 Arquitectura del Proyecto

- Programación estructurada
- Separación entre lógica matemática e interfaz gráfica
- Gestión de estado mediante variables globales controladas
- Representación de matrices como listas anidadas en Python

Ejemplo de estructura:

```python
[
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]


import tkinter as tk
import random
from tkinter import messagebox

def mostrar_menu():
    frame_escalar.pack_forget()
    frame_determinante.pack_forget()
    frame_operaciones.pack_forget()
    frame_menu.pack(fill="both", expand=True)

def mostrar_escalar():
    frame_menu.pack_forget()
    frame_escalar.pack(fill="both", expand=True)

def mostrar_determinante():
    frame_menu.pack_forget()
    frame_determinante.pack(fill="both", expand=True)

def mostrar_operaciones():
    frame_menu.pack_forget()
    frame_operaciones.pack(fill="both", expand=True)
    

def generar_matriz():
    global matriz
    
    try:
        filas = int(entry_filas.get())
        columnas = int(entry_columnas.get())
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa números enteros válidos para filas y columnas.")
        return
    
    matriz =[[random.randint(1, 10) for _ in range(columnas)] for _ in range(filas)]
    mostrar_matriz(matriz, texto_matriz)

def generar_matriz_determinante():
    global matriz
    
    try:
        filas = int(entry_filas_determinante.get())
        columnas = int(entry_columnas_determinante.get())
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa números enteros válidos para filas y columnas.")
        return
    
    if filas != columnas:
        messagebox.showerror("Error", "Para calcular el determinante, la matriz debe ser cuadrada.")
        return
    
    matriz =[[random.randint(1, 10) for _ in range(columnas)] for _ in range(filas)]
    mostrar_matriz(matriz, texto_matriz_determinante)

# operaciones escalar
def operar():
    global matriz
    try:
        num = int(entry_escalar.get())
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número entero válido para el escalar.")
        return
    
    op = operacion.get()

    if op == "suma":
        resultado = [[e + num for e in fila] for fila in matriz]
    elif op == "resta":
        resultado = [[e - num for e in fila] for fila in matriz]
    elif op == "multi":
        resultado = [[e * num for e in fila] for fila in matriz]
    elif op == "division":
        if num == 0:
            messagebox.showerror("Error", "No se puede dividir por cero")
            return
        resultado = [[e / num for e in fila] for fila in matriz]
    else:
        messagebox.showerror("Error", "Operación inválida")
        return

    mostrar_matriz(resultado, text_resultado)

#operaciones determinante
def transpuesta():
    global matriz

    transpuesta = [list(x) for x in zip(*matriz)]
    mostrar_matriz(transpuesta, text_resultado_determinante)

def traza():
    global matriz
    
    if not matriz:
        messagebox.showerror("Error", "Primero genera una matriz")
        return
    
    filas = len(matriz)
    columnas = len(matriz[0])

    if filas != columnas:
          messagebox.showerror("Error", "La matriz debe ser cuadrada")

    suma = 0
    for i in range(filas):
        suma += matriz[i][i]
    
    text_resultado_determinante.delete("1.0", tk.END)
    text_resultado_determinante.insert(tk.END, f"Traza = {suma}")


def operar_determinante():
    
    op = operacion_determinante.get()   
    if op == "transpuesta":
        transpuesta()
    elif op == "traza":
        traza()
    elif op == "adjunta":
        adjunta()
    elif op == "determinante":
        n = len(matriz)
        det = determinante_grande(matriz, n)
        text_resultado_determinante.delete("1.0", tk.END)
        text_resultado_determinante.insert(tk.END, f"Determinante = {det}")
    elif op == "inversa":
        inversa()

def adjunta():
  global matriz
  
  nueva_matriz = []
  multi=1
  for fila in matriz:
    nueva_fila = []
    for elemento in fila:
      nueva_fila.append(elemento*multi)
      multi*=-1
    nueva_matriz.append(nueva_fila)
    mostrar_matriz(nueva_matriz, text_resultado_determinante)

def determinante2x2(matriz):
    
    return matriz[0][0]*matriz[1][1] - matriz[0][1]*matriz[1][0]

def determinante3x3(matriz):
    
    a,b,c = matriz[0]
    d,e,f = matriz[1]
    g,h,i = matriz[2]
    return a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)

def determinante_grande(matriz, n):
    if n == 1:
        return matriz[0][0]

    if n == 2:
        return determinante2x2(matriz)

    det = 0

    for col in range(n):
        submatriz = []
        for fila in range(1, n):
            nueva_fila = []
            for c in range(n):
                if c != col:
                    nueva_fila.append(matriz[fila][c])
            submatriz.append(nueva_fila)

        signo = (-1)**col
        det += signo * matriz[0][col] * determinante_grande(submatriz, n-1)

    return det


def determinante_grande(matriz, n):
    if n == 1:
        return matriz[0][0]

    if n == 2:
        return determinante2x2(matriz)

    det = 0

    for col in range(n):
        submatriz = []
        for fila in range(1, n):
            nueva_fila = []
            for c in range(n):
                if c != col:
                    nueva_fila.append(matriz[fila][c])
            submatriz.append(nueva_fila)

        signo = (-1)**col
        det += signo * matriz[0][col] * determinante_grande(submatriz, n-1)

    return det

def inversa():
    global matriz
    

    if not matriz:
        messagebox.showerror("Error", "Primero genera una matriz")
        return

    n = len(matriz)

    if n != len(matriz[0]):
        messagebox.showerror("Error", "La matriz debe ser cuadrada")
        return

    det = determinante_grande(matriz, n)

    if det == 0:
        messagebox.showerror("Error", "La matriz no tiene inversa (determinante = 0)")
        return

    # Matriz de cofactores
    cofactores = []

    for fila in range(n):
        fila_cofactores = []
        for col in range(n):

            # Construir submatriz eliminando fila y columna
            submatriz = []
            for i in range(n):
                if i != fila:
                    nueva_fila = []
                    for j in range(n):
                        if j != col:
                            nueva_fila.append(matriz[i][j])
                    submatriz.append(nueva_fila)

            signo = (-1) ** (fila + col)
            det_sub = determinante_grande(submatriz, n-1)
            fila_cofactores.append(signo * det_sub)

        cofactores.append(fila_cofactores)

    # Adjunta = transpuesta de cofactores
    adjunta = [list(x) for x in zip(*cofactores)]

    # Dividir por el determinante
    inversa = [[adjunta[i][j] / det for j in range(n)] for i in range(n)]

    mostrar_matriz(inversa, text_resultado_determinante)

# inicio de operaciones entre matrices
def sumar(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def restar_matrices(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def hadamard(A, B):
    return [[A[i][j] * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]

def division_elem(A, B):
    resultado = []
    for i in range(len(A)):
        fila = []
        for j in range(len(A[0])):
            if B[i][j] == 0:
                messagebox.showerror("Error", "División por cero detectada")
                return None
            fila.append(A[i][j] / B[i][j])
        resultado.append(fila)
    return resultado

def producto(A, B):
    if len(A[0]) != len(B):
        messagebox.showerror("Error", "Columnas de A deben ser iguales a filas de B")
        return None
    
    resultado = []
    for i in range(len(A)):
        fila = []
        for j in range(len(B[0])):
            suma = 0
            for k in range(len(B)):
                suma += A[i][k] * B[k][j]
            fila.append(suma)
        resultado.append(fila)
    return resultado

def mostrar_matriz(matriz, widget):
    widget.delete("1.0", tk.END)
    for fila in matriz:
        widget.insert(tk.END, str(fila) + "\n")

def generar_matrices_operaciones():
    global matrizA, matrizB
    try:
        fA = int(entry_filasA.get())
        cA = int(entry_columnasA.get())
        fB = int(entry_filasB.get())
        cB = int(entry_columnasB.get())
    except ValueError:
        messagebox.showerror("Error", "Ingrese números válidos")
        return

    matrizA = [[random.randint(1,10) for _ in range(cA)] for _ in range(fA)]
    matrizB = [[random.randint(1,10) for _ in range(cB)] for _ in range(fB)]

    texto_matrices_operaciones.delete("1.0", tk.END)
    texto_matrices_operaciones.insert(tk.END, "Matriz A:\n")
    for fila in matrizA:
        texto_matrices_operaciones.insert(tk.END, str(fila)+"\n")

    texto_matrices_operaciones.insert(tk.END, "\nMatriz B:\n")
    for fila in matrizB:
        texto_matrices_operaciones.insert(tk.END, str(fila)+"\n")

def calcular_operaciones():
    global matrizA, matrizB

    if not matrizA or not matrizB:
        messagebox.showerror("Error", "Primero genera las matrices")
        return

    op = operacion_matrices.get()

    if op in ["A+B","A-B","Hadamard","A/B elem"]:
        if len(matrizA) != len(matrizB) or len(matrizA[0]) != len(matrizB[0]):
            messagebox.showerror("Error", "Las matrices deben tener mismas dimensiones")
            return

    if op == "A+B":
        R = sumar(matrizA, matrizB)
    elif op == "A-B":
        R = restar_matrices(matrizA, matrizB)
    elif op == "Hadamard":
        R = hadamard(matrizA, matrizB)
    elif op == "A/B elem":
        R = division_elem(matrizA, matrizB)
    elif op == "A·B":
        R = producto(matrizA, matrizB)
    else:
        return

    if R is None:
        return

    texto_resultado_operaciones.delete("1.0", tk.END)
    for fila in R:
        texto_resultado_operaciones.insert(tk.END, str(fila)+"\n")

#creación de la ventana principal
ventana = tk.Tk()
ventana.title("Calculadora de matrices")
ventana.geometry("600x800")
matriz=[]
matrizA=[]
matrizB=[]
#menu principal
frame_menu = tk.Frame(ventana)
tk.Label(frame_menu, text="Bienvenido a la calculadora de matrices").pack(pady=20)

tk.Button(frame_menu,text="Escalar", command=mostrar_escalar).pack(pady=10)
tk.Button(frame_menu,text="Determinante", command=mostrar_determinante).pack(pady=10)
tk.Button(frame_menu,text="Operaciones entre matrices", command=mostrar_operaciones).pack(pady=10)
#creacion de la matriz
frame_escalar = tk.Frame(ventana)
tk.Label(frame_escalar, text="Número de filas:").pack()
entry_filas = tk.Entry(frame_escalar)
entry_filas.pack()
tk.Label(frame_escalar, text="Número de columnas:").pack()
entry_columnas = tk.Entry(frame_escalar)
entry_columnas.pack()

tk.Button(frame_escalar, text="Generar Matriz", command=generar_matriz).pack(pady=10)

tk.Label(frame_escalar, text="Matriz generada:").pack()
texto_matriz = tk.Text(frame_escalar, height=10, width=50)
texto_matriz.pack()
#operaciones con escalar
tk.Label(frame_escalar, text="Número escalar:").pack()
entry_escalar = tk.Entry(frame_escalar)
entry_escalar.pack()
operacion = tk.StringVar()
operacion.set("suma")

tk.OptionMenu(frame_escalar, operacion, "suma", "resta", "multi", "division").pack(pady=10)

tk.Button(frame_escalar, text="Operar", command=operar).pack(pady=10)

tk.Label(frame_escalar, text="Resultado:").pack()
text_resultado = tk.Text(frame_escalar, height=10, width=50)
text_resultado.pack()



frame_menu.pack(fill="both", expand=True)

tk.Button(frame_escalar, text="Volver al menú",command=mostrar_menu).pack(pady=10)


#inicio del frame determinante
frame_determinante = tk.Frame(ventana)
#creacion de matriz para determinante
tk.Label(frame_determinante, text="Número de filas:").pack()
entry_filas_determinante=tk.Entry(frame_determinante)
entry_filas_determinante.pack()
tk.Label(frame_determinante, text="Número de columnas:").pack()
entry_columnas_determinante=tk.Entry(frame_determinante)
entry_columnas_determinante.pack()
tk.Button(frame_determinante, text="Generar Matriz", command=generar_matriz_determinante).pack(pady=10)
tk.Label(frame_determinante, text="Matriz generada:").pack()
texto_matriz_determinante=tk.Text(frame_determinante, height=10, width=50)
texto_matriz_determinante.pack()
#operaciones con determinante
operacion_determinante = tk.StringVar()
operacion_determinante.set("transpuesta")
tk.OptionMenu(frame_determinante, operacion_determinante, "transpuesta","traza","adjunta","determinante","inversa").pack(pady=10)
tk.Button(frame_determinante, text="Operar", command=operar_determinante).pack(pady=10)
tk.Label(frame_determinante, text="Resultado:").pack()
text_resultado_determinante = tk.Text(frame_determinante, height=10, width=50)
text_resultado_determinante.pack()

frame_menu.pack(fill="both", expand=True)
tk.Button(frame_determinante, text="Volver al menú",command=mostrar_menu).pack(pady=10)

#inicio del frame operaciones entre matrices
frame_operaciones = tk.Frame(ventana)
tk.Label(frame_operaciones, text="Dimensiones Matriz A").pack()
tk.Label(frame_operaciones, text="Filas A:").pack()
entry_filasA = tk.Entry(frame_operaciones)
entry_filasA.pack()
tk.Label(frame_operaciones, text="Columnas A:").pack()
entry_columnasA = tk.Entry(frame_operaciones)
entry_columnasA.pack()
tk.Label(frame_operaciones, text="Dimensiones Matriz B").pack()
tk.Label(frame_operaciones, text="Filas B:").pack()
entry_filasB = tk.Entry(frame_operaciones)
entry_filasB.pack()
tk.Label(frame_operaciones, text="Columnas B:").pack()
entry_columnasB = tk.Entry(frame_operaciones)
entry_columnasB.pack()
tk.Button(frame_operaciones, text="Generar matrices", command=generar_matrices_operaciones).pack(pady=10)
texto_matrices_operaciones = tk.Text(frame_operaciones, height=10, width=50)
texto_matrices_operaciones.pack()
operacion_matrices = tk.StringVar()
operacion_matrices.set("A+B")
tk.OptionMenu(frame_operaciones, operacion_matrices,"A+B","A-B","Hadamard","A/B elem","A·B").pack(pady=10)
tk.Button(frame_operaciones, text="Calcular", command=calcular_operaciones).pack(pady=10)
tk.Label(frame_operaciones, text="Resultado:").pack()
texto_resultado_operaciones = tk.Text(frame_operaciones, height=10, width=50)
texto_resultado_operaciones.pack()

tk.Button(frame_operaciones, text="Volver al menú", command=mostrar_menu).pack(pady=10)

ventana.mainloop()


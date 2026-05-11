# -*- coding: utf-8 -*-
"""
Created on Mon May 11 01:06:13 2026

@author: galax
"""
import numpy as np
import matplotlib.pyplot as plt

# Aceleración del sistema masa-resorte
# a = -(k/m)x
#aqui, Suponemos k/m = 1

def a(x, t):
    return -x



# Método de Verlet

def verlet(a, x0, v0, dt, Ns):

    resultados = []

    #inicial condicionando,,
    x_actual = x0

    x_anterior = x0 - dt * v0 + 0.5 * a(x0, 0.0) * dt**2

    t = 0.0

    #guardamos el primer punto
    resultados.append((t, x0))

    #Iteraciones
    for _ in range(1, Ns):

        x_siguiente = (
            2 * x_actual
            - x_anterior
            + dt**2 * a(x_actual, t)
        )

        t += dt

        resultados.append((t, x_siguiente))

        # Actualización temporal
        x_anterior = x_actual
        x_actual = x_siguiente

    return resultados


#parametrizando,,..,.,
x0 = 1.0
v0 = 0.0
dt = 0.2
Ns = 50


#simulando,,.
resultados = verlet(a, x0, v0, dt, Ns)

# Separar tiempo y posición
tiempo = [p[0] for p in resultados]
posicion = [p[1] for p in resultados]


#Graficando..
plt.figure(figsize=(8, 5))

plt.plot(
    tiempo,
    posicion,
    color='blue',
    linewidth=2,
    marker='o',
    markersize=4
)

plt.xlabel("Tiempo (s)")
plt.ylabel("Posición (m)")
plt.title("Sistema Masa-Resorte (Método de Verlet)")

plt.grid(True)

plt.show()


# Tabulando..
print("\nPrimeros 5 resultados:")
print("-" * 35)
print("Tiempo (s)    Posición (m)")
print("-" * 35)

for t, x in resultados[:5]:
    print(f"{t:<14.2f}{x:<14.6f}")

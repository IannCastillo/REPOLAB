# -*- coding: utf-8 -*-
"""
Created on Fri Jan 30 01:28:37 2026

@author: galax
"""

import numpy as np
import matplotlib.pyplot as plt

# ============================
# Parámetros del experimento
# ============================
n_puntos = 10_000
radio = 1.0

# ranumb gen
# Puntos uniformes en el cuadrado [-1, 1] x [-1, 1]
x = np.random.uniform(-radio, radio, n_puntos)
y = np.random.uniform(-radio, radio, n_puntos)

# Condición de pertenencia al círculo x^2 + y^2 <= r^2
distancia_cuadrada = x**2 + y**2
dentro = distancia_cuadrada <= radio**2

#área (Monte Carlo
puntos_dentro = np.sum(dentro)

area_cuadrado = (2 * radio)**2
area_aprox = (puntos_dentro / n_puntos) * area_cuadrado
area_real = np.pi * radio**2
error = abs(area_aprox - area_real)

print("\nSimulación Monte Carlo para el área de un círculo")
print("-" * 50)
print(f"Número total de puntos:     {n_puntos}")
print(f"Puntos dentro del círculo: {puntos_dentro}")
print(f"Área aproximada:           {area_aprox:.6f}")
print(f"Área real (πr²):           {area_real:.6f}")
print(f"Error absoluto:            {error:.6f}")
print("-" * 50)

plt.figure(figsize=(6, 6))

# x fuera del círculo
plt.scatter(x[~dentro], y[~dentro],
            s=1, color='black', label='Fuera del círculo')

#x dentro del círculo
plt.scatter(x[dentro], y[dentro],
            s=1, color='red', label='Dentro del círculo')

# Circunferencia ideal como referencia
theta = np.linspace(0, 2*np.pi, 400)
plt.plot(radio * np.cos(theta),
         radio * np.sin(theta),
         color='blue', linewidth=1, label='Circunferencia ideal')

plt.gca().set_aspect('equal')
plt.xlabel("x")
plt.ylabel("y")
plt.title("Monte Carlo: estimación del área de un círculo")
plt.legend(markerscale=5)

plt.tight_layout()
plt.show()
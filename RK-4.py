# -*- coding: utf-8 -*-
"""
Created on Mon April 29 03:38:30 2026

@author: galax
"""

import numpy as np
import matplotlib.pyplot as plt

#Definicion de la funcion f(E, x)
def f(E, x):
    try:
        return -16.4104 * ((E**4) / ((E**2 - 11.15e3)**2) * np.log((2 * (E**2 - 11.15e3)**2) / (6.8323e-3 * E**2)) - 1)
    except ZeroDivisionError:
        return 0

#Definicion de nuestro tetra-Runge-Kutta
def runge_kutta_4(f, E0, x0, xf, h):
    n = int((xf - x0) / h)  # número de pasos
    xs = np.zeros(n+1)
    Es = np.zeros(n+1)

    xs[0], Es[0] = x0, E0

    for i in range(n):
        k1 = h * f(Es[i], xs[i])
        k2 = h * f(Es[i] + 0.5*k1, xs[i] + 0.5*h)
        k3 = h * f(Es[i] + 0.5*k2, xs[i] + 0.5*h)
        k4 = h * f(Es[i] + k3, xs[i] + h)

        Es[i+1] = Es[i] + (k1 + 2*k2 + 2*k3 + k4) / 6
        xs[i+1] = xs[i] + h

    return xs, Es

#Parametros iniciales
E0 = 1e3  # Energia inicial MeV
x0 = 0.0        #x inicial
xf = 10      # x final
h = 0.01        # paso step leap

#Resolucion la EDO
x_vals, E_vals = runge_kutta_4(f, E0, x0, xf, h)

#Parte del dubijo y trazos
plt.plot(x_vals, E_vals, label="E(x)")
plt.xlabel("x")
plt.ylabel("E")
plt.title("Solución de dE/dx con RK4")
plt.legend()
plt.grid()
plt.show()
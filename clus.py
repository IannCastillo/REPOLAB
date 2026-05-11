# -*- coding: utf-8 -*-
"""
Created on Fri Feb 13 11:01:35 2026

@author: ianny
"""
#CLUSTER
import numpy as np
import matplotlib
matplotlib.use("Agg")   # ← backend sin pantalla
import matplotlib.pyplot as plt

# Parámetros
#MUESTRAS y Variables TCL
N = 100000        
n = 12            

# Generación de variables uniformes
U = np.random.rand(N, n)

# Suma normalizada (TCL)
Z = (np.sum(U, axis=1) - n/2) / np.sqrt(n/12)

# Histograma normalizado
plt.hist(Z, bins=100, density=True)
plt.xlabel("x")
plt.ylabel("Densidad")
plt.title("Aproximación Monte Carlo de una distribución Gaussiana")

# saaaviiing
plt.savefig("hisTCL.png", dpi=300)
plt.close()


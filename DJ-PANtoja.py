# -*- coding: utf-8 -*-
"""
Created on Tue May 1 10:45:01 2026

@author: galax
"""

import random
import math

# Parametros del problema
precio_venta = 35
costo_produccion = 25
precio_remate = 18

dias = 10000

#Politicas: producir entre 2 y 9 docenas
politicas = range(2, 10)

# Funcion de simulacion
def simular_politica(docenas_producidas):

    piezas_producidas = docenas_producidas * 12

    ganancias = []

    for _ in range(dias):

        # Demanda uniforme entre 3 y 7 docenas
        demanda_docenas = random.uniform(3, 7)

        # Convertimos a piezas
        demanda_piezas = round(demanda_docenas * 12)

        # Piezas vendidas normalmente
        vendidas = min(piezas_producidas, demanda_piezas)

        #Sobras
        sobrantes = piezas_producidas - vendidas

        #Y sobrantes de remate
        sobrantes_rematados = sobrantes * 0.70

       
        # Ingresos y costos
       
        ingreso_normal = vendidas * precio_venta
        ingreso_remate = sobrantes_rematados * precio_remate

        ingreso_total = ingreso_normal + ingreso_remate

        costo_total = piezas_producidas * costo_produccion

        # Ganancia del dia
        ganancia = ingreso_total - costo_total

        ganancias.append(ganancia)

  
    # Estadisticas
   
    promedio = sum(ganancias) / dias

    varianza = sum((g - promedio) ** 2 for g in ganancias) / dias

    desviacion = math.sqrt(varianza)

    return promedio, desviacion



# Resultados

print("\nSimulación Monte Carlo - Panadería Don Juan 10K")
print("-" * 55)
print("Docenas | Ganancia Promedio | Desviación Estándar")
print("-" * 55)

for politica in politicas:

    promedio, desviacion = simular_politica(politica)

    print(f"{politica:^8} | "
          f"{promedio:>19.2f} | "
          f"{desviacion:>20.2f}")
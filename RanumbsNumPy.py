# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import matplotlib.pyplot as plt

n_iter = 7000
minv = 1
maxv = 700

numbs = np.random.randint(minv, maxv + 1, size=n_iter)

plt.figure(figsize=(10,5))
bins = np.arange(minv, maxv + 2)
plt.hist(numbs, bins=bins, edgecolor='purple')
ticks = np.arange(minv, maxv + 1, 5)
plt.xticks(ticks)

vilabels ={10, 20, 30, 40, 50, 60, 70}
labels = [str(t) if t in vilabels else "" for t in ticks]
plt.gca().set_xticklabels(labels)

plt.xlabel("Ranumb 1-70")
plt.ylabel("Freq")
plt.title("Histograma de Ranumbs por 70i")
plt.tight_layout()
plt.show()
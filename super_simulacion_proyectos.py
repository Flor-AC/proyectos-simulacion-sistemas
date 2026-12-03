"""
    Proyecto: SUITE DE SIMULACION DE SISTEMAS UNIDAD 7: MASTER CLASS
    Grado: SEPTIMO GRADO    
"""

import os
import sys
import time
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Estilo visual moderno para las gráficas
plt.style.use('seaborn-v0_8-darkgrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 1.0

#Códigos de colos ansi para la consola
CLASS_Blue = "\033[94m"
CLASS_Green = "\033[92m"
CLASS_Yellow = "\033[93m"
CLASS_Red = "\033[91m"
CLASS_Cyan = "\033[96m"
CLASS_Bold = "\033[1m"
CLASS_Reset = "\033[0m"
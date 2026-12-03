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

#Códigos de color ansi para la consola
CLASS_Blue = "\033[94m"
CLASS_Green = "\033[92m"
CLASS_Yellow = "\033[93m"
CLASS_Red = "\033[91m"
CLASS_Cyan = "\033[96m"
CLASS_Bold = "\033[1m"
CLASS_Reset = "\033[0m"

def print_banner():
    print(f"{CLASS_Cyan}{CLASS_Bold}")
    print("╔══════════════════════════════════════════════════════════════════════════════╗")
    print("║ SIMULACIÓN DE SISTEMAS REALES - PROYECTOS INTEGRADORES (UNIDAD 7)            ║")
    print("║ Cátedra de Alta Especialización | Soluciones Cuantitativas & Analytics       ║")
    print("╚══════════════════════════════════════════════════════════════════════════════╝")
    print(f"{CLASS_Reset}")
    
def animar_carga(texto="Simulacion eventos estocásticos"):
    print(f"\\n{CLASS_YELLOW}⏳ {texto}", end="") 
    for _ in range(3): 
        time.sleep(0.12) 
        print(".", end="", flush=True) 
    print(f" ¡LISTO! {CLASS_RESET}\n")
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
    print(f"\\n{CLASS_Yellow}⏳ {texto}", end="") 
    for _ in range(3): 
        time.sleep(0.12) 
        print(".", end="", flush=True) 
    print(f" ¡LISTO! {CLASS_Reset}\n")

#Proyecto 1: Simulación de líneas de espera (Banco / Aereopuerto)

class SimulacionColas:
    def __init__(self, n_clientes=120, lambda_llegadas=3.0, mu_servicio=1.2, num_cajas=3):
        self.n = n_clientes
        self.lam = lambda_llegadas
        self.mu = mu_servicio
        self.c = num_cajas

    def ejecutar (self):
        animar_carga("Ejecutando motor de eventos discretos para Teoría de Colas (M/M/c)")
        np.random.seed(42)  # Para reproducibilidad

        #Generaciñon de arribos Poisson / Exponenciales
        t_entre_llegadas = np.random.exponential(1.0/self.lam, self.n)
        t_llegadas = np.cumsum(t_entre_llegadas)
        t_servicio = np.random.exponential(1.0/self.mu, self.n)

        cajas = [0.0] * self.c  # Tiempo de disponibilidad de cada caja
        historial = []

        for i in range (self.n):
            arr = t_llegadas[i]
            dur = t_servicio[i]

            #Asignar a la caja libre más próxima
            idx_caja = cajas.index(min(cajas))
            inicio = max(arr, cajas[idx_caja])
            espera = inicio - arr
            salida = inicio + dur
            sistema = salida - arr
            cajas[idx_caja] = salida

            historial.append({
                "Caja": idx_caja + 1,
                "Cliente": i + 1,
                "Llegada": arr,
                "Inicio Servicio": inicio,
                "Duración Servicio": dur,
                "Salida": salida,
                "Tiempo Espera": espera,
                "Tiempo en Sistema": sistema
            })

        df = pd.DataFrame(historial)

        #Métricas principales
        espera_prom = df["Tiempo Espera"].mean()
        sistema_prom = df["Tiempo en Sistema"].mean()
        espera_max = df["Tiempo Espera"].max()
        utilizacion = (df["Duración Servicio"].sum()) / (df["Salida"].max() * self.c) * 100

        print(f"{CLASS_Bold}{CLASS_Blue}REPORTES DE SIMULACÓN - SISTEMA DE COLAS MULTISERVIDOR (M/M/{self.c}){CLASS_Reset}")
        print("-"*75)
        print(f"Clientes Totales Atendidos: {self.n}")
        print(f"Tiempo Promedio en Fila: {CLASS_Bold}{espera_prom:.2f} min{CLASS_Reset}")
        print(f"Tiempo Promedio en el Sistema: {sistema_prom:.2f} min")
        print(f"Tiempo Máximo de Espera: {CLASS_Red}{espera_max:.2f} min{CLASS_Reset}")
        print(f"Ocupación de Cajas (U)  {CLASS_Green}{utilizacion:.2f}%{CLASS_Reset}")
        print("-"*75)

        #Generación de gráfica ejecutiva
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 4, 5))

        #Gráfica 1: Tiempos de espera por clientes
        ax1.plot(df["Cliente"], df["Tiempo Espera"], color='#1f77b4', lw=1.5, label ='Espera en Fila')
        ax1.axhline(espera_prom, color='#d62728', linestyle='--', label=f'Promedio Espera: {espera_prom:.2f} min')
        ax1.set_title("Tiempo de Espera por Cliente", fontsize=11, fontweight='bold')
        ax1.set_xlabel("Número de Cliente")
        ax1.set_ylabel("Tiempo de Espera (min)")
        ax1.legend(loc="upper right", fontsize=9)
        ax1.grid(True, linestyle='--', alpha=0.3)

        #Gráfica 2: Carga por caja
        carga_cajas = df.groupby('Caja')['Duración Servicio'].sum()
        ax2.bar(carga_cajas.index.astype(str), carga_cajas.values, color=['#2ca02c', '#ff7f0e', '#9467bd'])
        ax2.set_title("Distribución de Trabajo entre Cajas", frontsize=11, fontweight='bold')
        ax2.set_xlabel("Número de Caja")
        ax2.set_ylabel("Tiempo Total de Atención (min)")
        ax2.grid(True, linestyle='--', alpha=0.3)

        plt.tight_layout()
        plt.savefig("simulacion_colas.png", dpi=300)
        plt.close()
        print(f"{CLASS_Green}Gráfica de resultados generada: simulacion_colas.png{CLASS_Reset}\n")

# Menú interactivo
def main():
    while True:
        print_banner()
        print(f"{CLASS_Bold}Seleccione un Proyecto Integragor a Ejecutar:{CLASS_Reset}")
        print("[1] Proyecto 1: Líneas de Espera en Baco/Servicios (Teoría de Colas M/M/c)")
        print("[2] Proyecto 2: Gestión de Inventarios & Punto de Reorden (OXXO / Retail)")
        print("[3] Proyecto 3: Análisis Monte Carlo de Riesgo Financiero (Fintech / Inversiones)")
        print("[4] Proyecto 4: Ejecutar los 3 proyectos en Demo Completa")
        print("[Q] Salir del Sistema")

        opc = input(f"{CLASS_Bold}Ingrese su opción: (1-4 o Q): {CLASS_Reset}").strip().lower()

        if opc == '1':
            SimulacionColas().ejecutar()
        elif opc == '2':
            print(f"{CLASS_Yellow}Proyecto 2 aún no implementado. Próximamente...{CLASS_Reset}\n")
        elif opc == '3':
            print(f"{CLASS_Yellow}Proyecto 3 aún no implementado. Próximamente...{CLASS_Reset}\n")
        elif opc == '4':
            SimulacionColas().ejecutar()
            print(f"{CLASS_Yellow}Proyecto 2 aún no implementado. Próximamente...{CLASS_Reset}\n")
            print(f"{CLASS_Yellow}Proyecto 3 aún no implementado. Próximamente...{CLASS_Reset}\n")
        elif opc in ['q', 'quit', 'exit']:
            print(f"{CLASS_Cyan}Gracias por usar la Suite de Simulación de Sistemas. ¡Hasta pronto!{CLASS_Reset}")
            break
        else:
            print(f"{CLASS_Red}Opción inválida. Por favor, seleccione una opción válida.{CLASS_Reset}\n")

if __name__ == "__main__":
    main()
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
    print(f"\n{CLASS_Yellow}⏳{texto}", end="") 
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
        print(f"Ocupación de Cajas (U): {CLASS_Green}{utilizacion:.2f}%{CLASS_Reset}")
        print("-"*75)

        #Generación de gráfica ejecutiva
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 4.5))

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
        ax2.set_title("Distribución de Trabajo entre Cajas", fontsize=11, fontweight='bold')
        ax2.set_xlabel("Número de Caja")
        ax2.set_ylabel("Tiempo Total de Atención (min)")
        ax2.grid(True, linestyle='--', alpha=0.3)

        plt.tight_layout()
        plt.savefig("simulacion_colas.png", dpi=300)
        plt.close()
        print(f"{CLASS_Green}Gráfica de resultados generada: 'simulacion_colas.png'{CLASS_Reset}\n")

#Proyecto 2: Simulación de Inventarios Estocásticos (OXXO / Amazon)
class SimulacionInventarios:
    def __init__(self, dias = 60, inv_inicial=120, rop=40, q_pedido=80):
        self.dias = dias
        self.inv_inicial = inv_inicial
        self.rop = rop
        self.q_pedido = q_pedido
        
    def ejecutar(self):
        animar_carga("Simulando trayectoria diaria de inventario y punto de reorden (ROP)")
        np.random.seed(25)
        
        inv_actual = self.inv_inicial
        orden_camino = False
        dias_entrega = 0
        
        historial = []
        desabasto_dias = 0
        costo_pedidos = 0
        costo_almacen = 0
        costo_faltantes = 0
        
        for d in range(1, self.dias + 1):
            if orden_camino:
                dias_entrega -= 1
                if dias_entrega == 0:
                    inv_actual += self.q_pedido
                    orden_camino = False
                    
            demanda = np.random.poisson(lam=12)  # Demanda diaria promedio

            if inv_actual >= demanda:
                ventas = demanda
                faltantes = 0
                inv_actual -= demanda
            else:
                ventas = inv_actual
                faltantes = demanda - inv_actual
                inv_actual = 0
                desabasto_dias += 1
            
            pedido_hecho = False
            if inv_actual <= self.rop and not orden_camino:
                orden_camino = True
                dias_entrega = np.random.randint(2, 5)  # Lead time variable
                pedido_hecho = True
                costo_pedidos += 100  # Costo fijo por pedido
            
            costo_almacen += inv_actual * 1.5  # Costo de almacenamiento por unidad
            costo_faltantes += faltantes * 15  # Costo por unidad faltante
            
            historial.append({
                "Dia": d,
                "Inventario Inicial": inv_actual,
                "Demanda": demanda,
                "Ventas": ventas,
                "Faltantes": faltantes,
                "Pedido en Camino": orden_camino,
                "Pedido Hecho": pedido_hecho,
                "Días para Llegada": dias_entrega if orden_camino else 0
            })
            
        # --- TODO LO SIGUIENTE ESTÁ FUERA DEL CICLO FOR ---
        df = pd.DataFrame(historial)
        costo_total = costo_pedidos + costo_almacen + costo_faltantes
        
        print(f"{CLASS_Bold}{CLASS_Cyan}📦 REPORTES DE GESTIÓN DE INVENTARIO Y CADENA DE SUMINISTRO{CLASS_Reset}") 
        print("-" * 75) 
        print(f"Días Evaluados              : {self.dias} días") 
        print(f"Punto de Reorden (ROP)      : {self.rop} unidades") 
        print(f"Tamaño de Lote (Q)          : {self.q_pedido} unidades") 
        print(f"Costo Total de Operación    : {CLASS_Bold}${costo_total:,.2f}{CLASS_Reset}") 
        print(f"Días con Desabasto (Stock)  : {CLASS_Red if desabasto_dias > 0 else CLASS_Green}{desabasto_dias} días{CLASS_Reset}") 
        print("-" * 75) 
        
        # Gráfica en Diente de Sierra (Sawtooth chart)
        plt.figure(figsize=(10, 4.5)) 
        plt.plot(df['Dia'], df['Inventario Inicial'], color='#2ca02c', lw=2, label='Inventario Disponible') 
        plt.axhline(self.rop, color='#ff7f0e', linestyle='--', label=f'Punto de Reorden ROP ({self.rop} unids)') 
        plt.axhline(0, color='#d62728', linestyle=':', label='Límite de Desabasto') 
        
        # Marcar días de pedido
        dias_ped = df[df['Pedido Hecho'] == True]['Dia'] 
        plt.scatter(dias_ped, df[df['Pedido Hecho'] == True]['Inventario Inicial'], color='#1f77b4', zorder=5, s=60, label='Orden Colocada') 
        
        plt.title('Trayectoria Diaria de Inventario (Gráfica en Diente de Sierra)', fontsize=11, fontweight='bold') 
        plt.xlabel('Día de Operación') 
        plt.ylabel('Unidades en Bodega') 
        plt.legend(loc='upper right') 
        plt.grid(True, alpha=0.3) 
        plt.tight_layout() 
        
        # Nombre incremental para no sobrescribir corridas anteriores
        contador = 1
        while os.path.exists(f"grafica_inventarios_{contador}.png"):
            contador += 1
        nombre_archivo = f"grafica_inventarios_{contador}.png"
        
        plt.savefig(nombre_archivo, dpi=150) 
        plt.close() 
        
        print(f"{CLASS_Green}🖼️ Gráfica ejecutiva generada automáticamente: '{nombre_archivo}'{CLASS_Reset}\n")
            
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
            SimulacionInventarios().ejecutar()
        elif opc == '3':
            print(f"{CLASS_Yellow}Proyecto 3 aún no implementado. Próximamente...{CLASS_Reset}\n")
        elif opc == '4':
            SimulacionColas().ejecutar()
            SimulacionInventarios().ejecutar()
            print(f"{CLASS_Yellow}Proyecto 3 aún no implementado. Próximamente...{CLASS_Reset}\n")
        elif opc in ['q', 'quit', 'exit']:
            print(f"{CLASS_Cyan}Gracias por usar la Suite de Simulación de Sistemas. ¡Hasta pronto!{CLASS_Reset}")
            break
        else:
            print(f"{CLASS_Red}Opción inválida. Por favor, seleccione una opción válida.{CLASS_Reset}\n")

if __name__ == "__main__":
    main()
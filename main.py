import psutil
import time
import os

TDP_MAX = 15.0  # Vatios máximos de tu CPU
CONSUMO_IDLE = 2.0  # Vatios mínimos cuando no haces nada
RAM_ESTIMADA = 3.0  # Consumo promedio de 8GB RAM

def obtener_consumo():
    # 1. Obtenemos la carga de la CPU (0% a 100%)
    carga_cpu = psutil.cpu_percent(interval=1)
    
    # 2. Calculamos los vatios de la CPU basado en la carga
    # Fórmula: Consumo base + (Carga * Rango de potencia)
    vatios_cpu = CONSUMO_IDLE + (carga_cpu / 100) * (TDP_MAX - CONSUMO_IDLE)
    
    # 3. Sumamos RAM y un estimado de la placa/pantalla (en portátiles es bajo)
    vatios_totales = vatios_cpu + RAM_ESTIMADA
    
    return carga_cpu, vatios_cpu, vatios_totales

def monitor():
    print("--- MONITOR DE CONSUMO ESTIMADO (AMD RYZEN) ---")
    print("Calculando basado en carga de hardware...")
    time.sleep(1)
    
    acumulado_kwh = 0
    inicio_tiempo = time.time()

    try:
        while True:
            carga, cpu_w, total_w = obtener_consumo()
            
            # Cálculo de energía acumulada (kWh)
            # vatios * horas / 1000. Como medimos cada segundo: (W * 1s) / (3600s * 1000)
            acumulado_kwh += (total_w * 1) / 3600000
            
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f"ESTADO DEL SISTEMA")
            print("-" * 35)
            print(f"Uso de CPU:      {carga:>6}%")
            print(f"Consumo CPU:    {cpu_w:>6.2f} W")
            print(f"Consumo RAM:    {RAM_ESTIMADA:>6.2f} W")
            print("-" * 35)
            print(f"TOTAL ESTIMADO: {total_w:>6.2f} W")
            print("-" * 35)
            print(f"Energía usada:  {acumulado_kwh:.8f} kWh")
            
            print("\nPresiona Ctrl+C para salir")
            
    except KeyboardInterrupt:
        print("\n\nMonitor finalizado.")
        tiempo_total = (time.time() - inicio_tiempo) / 60
        print(f"Tiempo de sesión: {tiempo_total:.2f} minutos")
        print(f"Consumo final:    {acumulado_kwh:.8f} kWh")

if __name__ == "__main__":
    # Necesitas instalar psutil: pip install psutil
    monitor()

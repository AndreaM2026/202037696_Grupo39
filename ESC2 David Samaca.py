# CONTROL DE TEMPERATURA DEL AUTOCLAVE
# Sensor MAX31855 - Simulación de lógica de control

temperatura = 110
ciclos_muestreo = 10

for ciclo in range(1, ciclos_muestreo + 1):

    print(f"\nCiclo de muestreo: {ciclo}")
    print(f"Temperatura actual: {temperatura} °C")

    # Condición crítica de seguridad
    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        break

    # Zona de calentamiento
    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2

    # Zona estable
    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1

    # Zona de enfriamiento
    else:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

print("\nFin de la simulación.")

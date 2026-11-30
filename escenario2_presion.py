
# ESCENARIO 2: Dosificación de Presión en Red de Gas Natural
# Transductor XMLP010BC71F

presion = 1.5

for lectura in range(1, 11):
    print(f"\nLectura número: {lectura}")
    print(f"Presión actual: {presion:.2f} Bar")

    if presion >= 6.0:
        print("CRÍTICO: Ruptura inminente. Abortar.")
        break

    elif presion < 2.0:
        print("Acción: Inyectando presión a la red")
        presion += 0.5

    elif presion >= 2.0 and presion <= 4.5:
        print("Acción: Flujo nominal estabilizado")
        presion += 0.1

    else:
        print("Acción: Purga de emergencia abierta")
        presion -= 0.8

print("\nMonitoreo finalizado.")

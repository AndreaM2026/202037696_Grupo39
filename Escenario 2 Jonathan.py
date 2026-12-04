import time

chequeo_baterias = True
voltios = 31.0
INA219_LIMITE = 26.0

while chequeo_baterias:
    if voltios > 30:
        print(f"{voltios}V -> PELIGRO: Sobretension extrema.")
        print("Fusible abierto.")
        chequeo_baterias = False
        break

    elif voltios > INA219_LIMITE:
        print(f"{voltios}V -> FALLA: Supera limite INA219 (26V).")
        print("Revisar divisor.")
        time.sleep(1)
        voltios = 25.5
        continue

    elif voltios < 21:
        print(f"{voltios}V -> Proteccion: Desconexion por descarga")
        voltios += 1.0
        time.sleep(0.5)

    elif 21 <= voltios <= 27.5:
        print(f"{voltios:.1f}V -> Sistema operativo en flotacion")
        voltios += 0.2
        time.sleep(0.5)
        if voltios >= 24.6:
            chequeo_baterias = False

    else:
        print(f"{voltios}V -> Proteccion: Disipador termico activado")
        voltios -= 1.5
        time.sleep(0.5)

mapa_bme680 = {
    "0x60": {"status": True, "calib_val": 12, "limit": 100},
    "0x61": {"status": True, "calib_val": 55, "limit": 200},
    "0x62": {"status": False, "calib_val": 88, "limit": 90}
}

print("--- SISTEMA DE CONSULTA SEGURA BME680 ---")
print(f"Registros disponibles: {list(mapa_bme680.keys())}")

# Control numérico para evitar desbordamiento de memoria / bucle infinito
intentos = 0
MAX_INTENTOS = 5

while intentos < MAX_INTENTOS:
    direccion = input("\nIngrese una dirección hexadecimal a consultar (ej: 0x60): ").strip()
    
    # MÉTODO SEGURO .get() - No arroja KeyError, retorna None si no existe
    datos = mapa_bme680.get(direccion)

    if datos is not None:
        print(f"\n[CONSULTA EXITOSA] Especificaciones para {direccion}:")
        # Retorna ordenadamente sus especificaciones
        for clave, valor in datos.items():
            print(f"  - {clave}: {valor}")
        break # Sale del ciclo si encontró
    else:
        intentos += 1
        print(f"[ERROR] Registro '{direccion}' no encontrado. Intento {intentos}/{MAX_INTENTOS}")
        
        if intentos == MAX_INTENTOS:
            print("\nSe alcanzó el límite máximo de intentos. Programa finalizado por seguridad.")


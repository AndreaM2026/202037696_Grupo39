# ESCENARIO 3: Medidor de Flujo Ultrasónico TUF-2000M
# Paso 4: Programación del Script de Consulta Segura

# Diccionario Modbus corregido y organizado
modbus_tuf = {
    "0x01": {
        "nombre": "Caudal Instantaneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding"
    },
    "0x03": {
        "nombre": "Velocidad del Fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input"
    },
    "0x09": {
        "nombre": "Totalizador Positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding"
    }
}

# Limite numerico de consultas para evitar ciclos infinitos
MAX_CONSULTAS = 5
contador = 0

print("=" * 50)
print(" SISTEMA DE CONSULTA MODBUS - TUF-2000M")
print("=" * 50)
print("Registros disponibles:")
print("0x01 - Caudal Instantaneo")
print("0x03 - Velocidad del Fluido")
print("0x09 - Totalizador Positivo")
print("-" * 50)

while contador < MAX_CONSULTAS:
    consulta = input(
        "\nIngrese direccion o nombre del registro "
        "(o escriba salir): "
    ).strip()

    if consulta.lower() == "salir":
        print("Consulta finalizada por el usuario.")
        break

    contador += 1

    # Busqueda segura usando get()
    registro = modbus_tuf.get(consulta.upper())

    # Si no se encuentra por direccion, buscar por nombre
    if registro is None:
        for datos in modbus_tuf.values():
            if consulta.lower() == datos.get("nombre", "").lower():
                registro = datos
                break

    if registro is not None:
        print("\n--- REGISTRO ENCONTRADO ---")
        print(f"Nombre: {registro.get('nombre', 'No disponible')}")
        print(f"Unidad: {registro.get('unit', 'No disponible')}")
        print(f"Multiplicador: {registro.get('multiplier', 'No disponible')}")
        print(f"Tipo Modbus: {registro.get('modbus_type', 'No disponible')}")
    else:
        print("\nERROR CONTROLADO: Registro no encontrado.")
        print("Verifique la direccion o el nombre ingresado.")

    print(f"Consultas realizadas: {contador}/{MAX_CONSULTAS}")

if contador >= MAX_CONSULTAS:
    print("\nLimite maximo de consultas alcanzado.")

print("Programa terminado.")

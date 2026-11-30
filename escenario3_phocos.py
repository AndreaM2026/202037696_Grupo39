
# ESCENARIO 3: Controlador de Carga Solar Fotovoltaica
# Modulo Phocos MPPT

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },

    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },

    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

print("Mapa de registros Phocos MPPT")
print(mppt_phocos)

# CONSULTA DINAMICA Y SEGURA DE REGISTROS

def consultar_registro(direccion):
    registro = mppt_phocos.get(direccion)

    if registro is not None:
        print("\nRegistro encontrado:", direccion)
        print("Origen:", registro.get("hardware_source", "No disponible"))
        print("Limite seguro:", registro.get("max_safe_value", "No disponible"))
        print("Bandera del sistema:", registro.get("system_flag", "No disponible"))
    else:
        print("\nRegistro no encontrado:", direccion)


consultar_registro("0x10")
consultar_registro("0x11")
consultar_registro("0x15")
consultar_registro("0x20")

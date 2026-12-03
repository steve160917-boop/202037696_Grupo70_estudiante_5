"""Consulta segura de registros Phocos MPPT 100/40."""
mppt_phocos = {
    "0x10": {"hardware_source": "PV_ARRAY", "max_safe_value": 150.0, "system_flag": True},
    "0x11": {"hardware_source": "BATTERY", "max_safe_value": 60.0, "system_flag": True},
    "0x15": {"hardware_source": "LOAD_RELAY", "max_safe_value": 20.0, "system_flag": False},
}
print("=== Consulta de Registros Phocos MPPT 100/40 ===")
print("Registros disponibles: 0x10, 0x11, 0x15")
print("Escriba 'salir' para terminar\n")
intentos = 0
max_intentos = 10
while intentos < max_intentos:
    direccion = input("Ingrese direccion Hex: ").strip()
    if direccion.lower() == "salir":
        print("Saliendo del sistema...")
        break
    registro = mppt_phocos.get(direccion)
    if registro is not None:
        print(f"\n[EXITO] Registro {direccion} encontrado:")
        print(f" - Origen: {registro.get('hardware_source')}")
        print(f" - Limite: {registro.get('max_safe_value')}")
        print(f" - Bandera: {registro.get('system_flag')}\n")
    else:
        print(f"\n[ERROR] Direccion {direccion} no existe.")
        print("Use solo: 0x10, 0x11, 0x15\n")
        intentos += 1
    continuar = input("¿Desea consultar otra? (s/n): ").strip().lower()
    if continuar != "s":
        print("Consulta finalizada.")
        break
if intentos >= max_intentos:
    print("Se alcanzo el limite maximo de consultas.")

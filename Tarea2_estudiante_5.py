"""Control de flujo en destiladora de bioetanol.
Rango optimo: 12 a 18 L/min. Limite: 50 ciclos.
Turbulencia: > 25 L/min.
"""
caudal = 10.0
for ciclo in range(50):
    if caudal > 25:
        print(f"Ciclo {ciclo}: {caudal:.1f} L/min - Lote descartado por turbulencia")
        break
    elif caudal < 12:
        print(f"Ciclo {ciclo}: {caudal:.1f} L/min - Abriendo electrovalvula")
        caudal += 1.5
    elif 12 <= caudal <= 18:
        print(f"Ciclo {ciclo}: {caudal:.1f} L/min - Caudal optimo")
        caudal += 0.1
    else:
        print(f"Ciclo {ciclo}: {caudal:.1f} L/min - Cerrando compuerta por exceso")
        caudal -= 2.0
else:
    print(f"\nProceso completado: 50 ciclos - Caudal final {caudal:.1f} L/min")

from datetime import date, timedelta


def racha_recursiva(fechas, fecha_referencia):
    """Cuenta recursivamente los días consecutivos hacia atrás."""
    if fecha_referencia not in fechas:
        return 0
    return 1 + racha_recursiva(fechas, fecha_referencia - timedelta(days=1))


def calcular_racha(habito):
    fechas = {date.fromisoformat(f) for f in habito["fechas"]}
    if not fechas:
        return 0
    hoy = date.today()
    if hoy in fechas:
        inicio = hoy
    elif hoy - timedelta(days=1) in fechas:
        inicio = hoy - timedelta(days=1)
    else:
        return 0
    return racha_recursiva(fechas, inicio)


def obtener_medallas(racha):
    medallas = []
    if racha >= 3:
        medallas.append("🥉 Constancia: 3 días")
    if racha >= 7:
        medallas.append("🥈 Disciplina: 7 días")
    if racha >= 30:
        medallas.append("🥇 Hábito consolidado: 30 días")
    return medallas


def calcular_estadistica_semanal(habito):
    fechas = {date.fromisoformat(f) for f in habito["fechas"]}
    hoy = date.today()
    cumplidos = sum(1 for d in range(7) if hoy - timedelta(days=d) in fechas)
    return cumplidos, (cumplidos / 7) * 100


def mostrar_estadisticas(habitos):
    if not habitos:
        print("No hay hábitos para mostrar. Agrega uno primero.")
        return
    print("\n========== ESTADÍSTICAS ==========")
    for habito in habitos:
        racha = calcular_racha(habito)
        cumplidos, porcentaje = calcular_estadistica_semanal(habito)
        bloques = round(porcentaje / 10)
        barra = "█" * bloques + "░" * (10 - bloques)
        print(f"\nHábito: {habito['nombre']}")
        print(f"Racha actual: {racha} día(s)")
        print(f"Últimos 7 días: {cumplidos}/7")
        print(f"Progreso: [{barra}] {porcentaje:.1f}%")
        medallas = obtener_medallas(racha)
        print("Medallas: " + " | ".join(medallas) if medallas else
              "Medallas: todavía no has obtenido medallas.")
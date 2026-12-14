import json
from datetime import date
from pathlib import Path

ARCHIVO_DATOS = Path(__file__).with_name("habitos.json")


def cargar_datos():
    if not ARCHIVO_DATOS.exists():
        return []
    try:
        with ARCHIVO_DATOS.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
        if not isinstance(datos, list):
            return []
        resultado = []
        for h in datos:
            if isinstance(h, dict) and isinstance(h.get("nombre"), str) and isinstance(h.get("fechas"), list):
                fechas = []
                for f in h["fechas"]:
                    try:
                        date.fromisoformat(f)
                        if f not in fechas:
                            fechas.append(f)
                    except (TypeError, ValueError):
                        pass
                nombre = h["nombre"].strip()
                if nombre:
                    resultado.append({"nombre": nombre, "fechas": sorted(fechas)})
        return resultado
    except (OSError, json.JSONDecodeError):
        print("No fue posible leer los datos. Se iniciará una lista vacía.")
        return []


def guardar_datos(habitos):
    try:
        with ARCHIVO_DATOS.open("w", encoding="utf-8") as archivo:
            json.dump(habitos, archivo, ensure_ascii=False, indent=4)
        return True
    except OSError:
        print("Error: no se pudieron guardar los datos.")
        return False


def buscar_habito(habitos, nombre):
    buscado = nombre.strip().casefold()
    for i, habito in enumerate(habitos):
        if habito["nombre"].casefold() == buscado:
            return i
    return -1


def agregar_habito(habitos):
    nombre = input("Nombre del nuevo hábito: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
    elif buscar_habito(habitos, nombre) != -1:
        print("Ese hábito ya está registrado.")
    else:
        habitos.append({"nombre": nombre, "fechas": []})
        if guardar_datos(habitos):
            print(f"¡Hábito '{nombre}' agregado correctamente!")


def mostrar_habitos(habitos):
    if not habitos:
        print("\nTodavía no tienes hábitos registrados.")
        return
    print("\n--- MIS HÁBITOS ---")
    for i, habito in enumerate(habitos, 1):
        print(f"{i}. {habito['nombre']} ({len(habito['fechas'])} días cumplidos)")


def marcar_cumplido(habitos):
    if not habitos:
        print("Primero debes agregar un hábito.")
        return False
    mostrar_habitos(habitos)
    nombre = input("\nEscribe el nombre del hábito cumplido: ").strip()
    posicion = buscar_habito(habitos, nombre)
    if posicion == -1:
        print("No se encontró ese hábito.")
        return False
    hoy = date.today().isoformat()
    fechas = habitos[posicion]["fechas"]
    if hoy in fechas:
        print("Ese hábito ya está marcado como cumplido hoy.")
        return False
    fechas.append(hoy)
    fechas.sort()
    if guardar_datos(habitos):
        print("¡Cumplimiento registrado!")
        return True
    return False


def consultar_habito(habitos, calcular_racha, calcular_estadistica_semanal):
    if not habitos:
        print("No hay hábitos registrados.")
        return
    mostrar_habitos(habitos)
    nombre = input("\n¿Qué hábito deseas consultar?: ").strip()
    posicion = buscar_habito(habitos, nombre)
    if posicion == -1:
        print("No se encontró ese hábito.")
        return
    habito = habitos[posicion]
    print(f"\n--- DETALLE: {habito['nombre']} ---")
    print(f"Días cumplidos en total: {len(habito['fechas'])}")
    print(f"Racha actual: {calcular_racha(habito)} día(s)")
    if habito["fechas"]:
        print("Fechas de cumplimiento:")
        for fecha in sorted(habito["fechas"], reverse=True):
            print(f"- {fecha}")
    else:
        print("Todavía no hay fechas registradas.")
    cumplidos, porcentaje = calcular_estadistica_semanal(habito)
    print(f"Últimos 7 días: {cumplidos}/7 ({porcentaje:.1f}%)")


def eliminar_habito(habitos):
    if not habitos:
        print("No hay hábitos para eliminar.")
        return
    mostrar_habitos(habitos)
    nombre = input("\nNombre del hábito que deseas eliminar: ").strip()
    posicion = buscar_habito(habitos, nombre)
    if posicion == -1:
        print("No se encontró ese hábito.")
        return
    confirmar = input(f"¿Seguro que deseas eliminar '{habitos[posicion]['nombre']}'? (s/n): ").strip().lower()
    if confirmar == "s":
        eliminado = habitos.pop(posicion)
        if guardar_datos(habitos):
            print(f"Se eliminó el hábito '{eliminado['nombre']}'.")
    else:
        print("Operación cancelada.")
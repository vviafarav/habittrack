import json
import random
from datetime import date, timedelta
from pathlib import Path

ARCHIVO_DATOS = Path(__file__).with_name("habitos.json")

MENSAJES = [
    "¡Cada pequeño paso cuenta!",
    "La constancia construye grandes resultados.",
    "¡Vas por buen camino! Sigue así.",
    "Un día a la vez: lo importante es continuar.",
    "¡Buen trabajo! Tu esfuerzo está dando frutos."
]


def cargar_datos():
    """Lee los hábitos guardados. Si el archivo no existe, inicia una lista vacía."""
    if not ARCHIVO_DATOS.exists():
        return []

    try:
        with ARCHIVO_DATOS.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if not isinstance(datos, list):
            print("El archivo de datos no tiene el formato esperado. Se iniciará vacío.")
            return []

        # Validación básica de los registros cargados.
        habitos_validos = []
        for habito in datos:
            if (
                isinstance(habito, dict)
                and isinstance(habito.get("nombre"), str)
                and isinstance(habito.get("fechas"), list)
            ):
                fechas_validas = []
                for fecha in habito["fechas"]:
                    try:
                        date.fromisoformat(fecha)
                        if fecha not in fechas_validas:
                            fechas_validas.append(fecha)
                    except (TypeError, ValueError):
                        continue
                habitos_validos.append({
                    "nombre": habito["nombre"].strip(),
                    "fechas": sorted(fechas_validas)
                })
        return [h for h in habitos_validos if h["nombre"]]

    except (OSError, json.JSONDecodeError):
        print("No fue posible leer los datos. Se iniciará una lista vacía.")
        return []


def guardar_datos(habitos):
    """Guarda todos los hábitos en un archivo JSON."""
    try:
        with ARCHIVO_DATOS.open("w", encoding="utf-8") as archivo:
            json.dump(habitos, archivo, ensure_ascii=False, indent=4)
        return True
    except OSError:
        print("Error: no se pudieron guardar los datos.")
        return False


def buscar_habito(habitos, nombre):
    """Devuelve la posición de un hábito o -1 si no existe."""
    nombre_buscado = nombre.strip().casefold()
    for i, habito in enumerate(habitos):
        if habito["nombre"].casefold() == nombre_buscado:
            return i
    return -1


def agregar_habito(habitos):
    """Solicita el nombre y agrega un hábito si no está repetido."""
    nombre = input("Nombre del nuevo hábito: ").strip()

    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    if buscar_habito(habitos, nombre) != -1:
        print("Ese hábito ya está registrado.")
        return

    habitos.append({"nombre": nombre, "fechas": []})
    if guardar_datos(habitos):
        print(f"¡Hábito '{nombre}' agregado correctamente!")


def mostrar_habitos(habitos):
    """Muestra los hábitos registrados."""
    if not habitos:
        print("\nTodavía no tienes hábitos registrados.")
        return

    print("\n--- MIS HÁBITOS ---")
    for i, habito in enumerate(habitos, start=1):
        print(f"{i}. {habito['nombre']} ({len(habito['fechas'])} días cumplidos)")


def marcar_cumplido(habitos):
    """Registra el cumplimiento de un hábito en la fecha actual."""
    if not habitos:
        print("Primero debes agregar un hábito.")
        return

    mostrar_habitos(habitos)
    nombre = input("\nEscribe el nombre del hábito cumplido: ").strip()
    posicion = buscar_habito(habitos, nombre)

    if posicion == -1:
        print("No se encontró ese hábito.")
        return

    hoy = date.today().isoformat()
    fechas = habitos[posicion]["fechas"]

    if hoy in fechas:
        print("Ese hábito ya está marcado como cumplido hoy.")
        return

    fechas.append(hoy)
    fechas.sort()

    if guardar_datos(habitos):
        print("¡Cumplimiento registrado!")
        print(random.choice(MENSAJES))


def racha_recursiva(fechas, fecha_referencia):
    """
    Calcula recursivamente los días consecutivos hacia atrás.
    fechas debe ser un conjunto de objetos date.
    """
    if fecha_referencia not in fechas:
        return 0
    return 1 + racha_recursiva(fechas, fecha_referencia - timedelta(days=1))


def calcular_racha(habito):
    """Calcula la racha actual; permite que el último cumplimiento sea ayer."""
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
    """Devuelve las medallas obtenidas según la racha."""
    medallas = []
    if racha >= 3:
        medallas.append("🥉 Constancia: 3 días")
    if racha >= 7:
        medallas.append("🥈 Disciplina: 7 días")
    if racha >= 30:
        medallas.append("🥇 Hábito consolidado: 30 días")
    return medallas


def calcular_estadistica_semanal(habito):
    """Calcula cuántos de los últimos siete días se cumplió el hábito."""
    fechas = {date.fromisoformat(f) for f in habito["fechas"]}
    hoy = date.today()
    dias_cumplidos = sum(
        1 for desplazamiento in range(7)
        if hoy - timedelta(days=desplazamiento) in fechas
    )
    porcentaje = (dias_cumplidos / 7) * 100
    return dias_cumplidos, porcentaje


def mostrar_estadisticas(habitos):
    """Presenta rachas, progreso semanal y medallas."""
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
        if medallas:
            print("Medallas: " + " | ".join(medallas))
        else:
            print("Medallas: todavía no has obtenido medallas.")


def consultar_habito(habitos):
    """Muestra el historial y el progreso de un hábito específico."""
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
    print(f"Cumplimiento de los últimos 7 días: {cumplidos}/7 ({porcentaje:.1f}%)")


def eliminar_habito(habitos):
    """Elimina un hábito después de confirmar la decisión."""
    if not habitos:
        print("No hay hábitos para eliminar.")
        return

    mostrar_habitos(habitos)
    nombre = input("\nNombre del hábito que deseas eliminar: ").strip()
    posicion = buscar_habito(habitos, nombre)

    if posicion == -1:
        print("No se encontró ese hábito.")
        return

    confirmacion = input(
        f"¿Seguro que deseas eliminar '{habitos[posicion]['nombre']}'? (s/n): "
    ).strip().lower()

    if confirmacion == "s":
        eliminado = habitos.pop(posicion)
        if guardar_datos(habitos):
            print(f"Se eliminó el hábito '{eliminado['nombre']}'.")
    else:
        print("Operación cancelada.")


def mostrar_menu():
    """Imprime las opciones disponibles."""
    print("\n========== HABITTRACK ==========")
    print("1. Agregar un hábito")
    print("2. Marcar un hábito como cumplido hoy")
    print("3. Consultar un hábito")
    print("4. Mostrar todos los hábitos")
    print("5. Ver estadísticas y medallas")
    print("6. Eliminar un hábito")
    print("7. Guardar y salir")


def ejecutar_programa():
    """Controla el menú principal y la ejecución del programa."""
    habitos = cargar_datos()
    print("¡Bienvenido/a a HabitTrack!")
    print("Tus hábitos se guardan automáticamente.")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-7): ").strip()

        if opcion == "1":
            agregar_habito(habitos)
        elif opcion == "2":
            marcar_cumplido(habitos)
        elif opcion == "3":
            consultar_habito(habitos)
        elif opcion == "4":
            mostrar_habitos(habitos)
        elif opcion == "5":
            mostrar_estadisticas(habitos)
        elif opcion == "6":
            eliminar_habito(habitos)
        elif opcion == "7":
            if guardar_datos(habitos):
                print("Datos guardados. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Ingresa un número del 1 al 7.")


if __name__ == "__main__":
    ejecutar_programa()
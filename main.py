from gestion_habitos import (
    cargar_datos, guardar_datos, agregar_habito, mostrar_habitos,
    marcar_cumplido, consultar_habito, eliminar_habito
)
from estadisticas import (
    calcular_racha, calcular_estadistica_semanal, mostrar_estadisticas
)
from mensajes import mostrar_mensaje_motivacional


def mostrar_menu():
    print("\n========== HABITTRACK ==========")
    print("1. Agregar un hábito")
    print("2. Marcar un hábito como cumplido hoy")
    print("3. Consultar un hábito")
    print("4. Mostrar todos los hábitos")
    print("5. Ver estadísticas y medallas")
    print("6. Eliminar un hábito")
    print("7. Guardar y salir")


def ejecutar_programa():
    habitos = cargar_datos()
    print("¡Bienvenido/a a HabitTrack!")
    print("Tus hábitos se guardan automáticamente.")

    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-7): ").strip()

        if opcion == "1":
            agregar_habito(habitos)
        elif opcion == "2":
            if marcar_cumplido(habitos):
                mostrar_mensaje_motivacional()
        elif opcion == "3":
            consultar_habito(habitos, calcular_racha, calcular_estadistica_semanal)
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
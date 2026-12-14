import random

MENSAJES = [
    "¡Cada pequeño paso cuenta!",
    "La constancia construye grandes resultados.",
    "¡Vas por buen camino! Sigue así.",
    "Un día a la vez: lo importante es continuar.",
    "¡Buen trabajo! Tu esfuerzo está dando frutos."
]


def mostrar_mensaje_motivacional():
    """Muestra un mensaje motivacional aleatorio."""
    print(random.choice(MENSAJES))
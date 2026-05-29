import webbrowser
import random
import time
import urllib.parse
import ctypes

# Ocultar consola
ctypes.windll.user32.ShowWindow(
    ctypes.windll.kernel32.GetConsoleWindow(),
    0
)

busquedas = [
    "como apagar el sol",
    "mi hamster controla el gobierno",
    "como hablar fluido pingüino",
    "porque mi teclado me insulta",
    "como domesticar una nube",
    "mi tostadora tiene conciencia",
    "como convertirme en npc",
    "mi silla gamer me observa",
    "porque los patos me persiguen",
    "como saber si soy pan"
]

while True:

    texto = random.choice(busquedas)

    query = urllib.parse.quote(texto)

    url = f"https://www.google.com/search?q={query}"

    webbrowser.open(url)

    time.sleep(5)

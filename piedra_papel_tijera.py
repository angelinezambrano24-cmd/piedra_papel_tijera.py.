
import random

opciones = ("piedra", "papel", "tijera")

marcador = {
    "victorias": 0,
    "derrotas": 0,
    "empates": 0
}

historial = []


def jugar():
    print("\n--- NUEVA PARTIDA ---")
    jugador = input("Elige piedra, papel o tijera: ").lower().strip()

    if jugador not in opciones:
        print("Opción no válida. Inténtalo nuevamente.")
        return

    computadora = random.choice(opciones)

    print("Tu elección:", jugador)
    print("Elección de la computadora:", computadora)

    if jugador == computadora:
        resultado = "Empate"
        marcador["empates"] += 1

    elif (
        (jugador == "piedra" and computadora == "tijera") or
        (jugador == "papel" and computadora == "piedra") or
        (jugador == "tijera" and computadora == "papel")
    ):
        resultado = "Victoria"
        marcador["victorias"] += 1

    else:
        resultado = "Derrota"
        marcador["derrotas"] += 1

    print("Resultado:", resultado)

    historial.append({
        "jugador": jugador,
        "computadora": computadora,
        "resultado": resultado
    })


def mostrar_marcador():
    print("\n--- MARCADOR ---")
    print("Victorias:", marcador["victorias"])
    print("Derrotas:", marcador["derrotas"])
    print("Empates:", marcador["empates"])


def mostrar_historial():
    print("\n--- HISTORIAL DE PARTIDAS ---")

    if len(historial) == 0:
        print("Todavía no hay partidas registradas.")
    else:
        for numero, partida in enumerate(historial, start=1):
            print(
                numero, 
                partida["jugador"],
                partida["computadora"],
                partida["resultado"]
            )


def menu():
    while True:
        print("\n=== PIEDRA, PAPEL O TIJERA ===")
        print("1. Jugar")
        print("2. Ver marcador")
        print("3. Ver historial")
        print("4. Salir")

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            jugar()
        elif opcion == "2":
            mostrar_marcador()
        elif opcion == "3":
            mostrar_historial()
        elif opcion == "4":
            print("Gracias por jugar.")
            break
        else:
            print("Opción no válida. Inténtalo nuevamente.")


menu()

import requests


def trivia_fetch(num):
    url = f"http://numbersapi.com/{num}?json"
    response = requests.get(url)
    data = response.json()
    return data


def main():
    print("---bienvenido al quiz de numero con api---")
    print("responder tres rondas.")
    puntuacion = 0
    for ronda in range(1, 4):
        print(f"Ronda {ronda}")
        numero_usuario = int(input("ingrese un numero entero:"))
        data = trivia_fetch(numero_usuario)
        print("dato curioso sobre tu numero:")
        print(data["text"])
        print("pregunta:¿el numero que ingresaste coincide con el dato?")
        respuesta = input("responde si/no").lower()
        if respuesta == "si":
            puntuacion = puntuacion + 1
            print("correcto, suma un punto")
        else:
            print("incorrecto")
        print("")

    print("quiz terminado")
    print(f"tu puntuacion fue: {puntuacion}")
    print("gracias por participar")


if __name__ == "__main__":
    main()


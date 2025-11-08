libro = int(25000)
cupon = "LIBRO10"

while True:

    while True:
            try:
                pregunta = int(input("Hola, Quieres comprar un libro? \n 1. Si \n 2. No \n Tu respuesta es: "))
                break
            except ValueError:
                print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(pregunta == 2):
        print("Entiendo hasta la proxima...")
        break
    else:
        print("Que bueno continuemos: \n")

    while True:
            try:
                mensaje = int(input("Eres estudiante? \n 1. Si \n 2. No \n Tu respuesta es: "))
                break
            except ValueError:
                print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    descuento1 = libro * 0.85
    descuento2 = descuento1 * 0.90

    if(mensaje == 1):
        print(f"Que bueno, Tenemos un descuento para estudiantes del 15% \n Este es tu total de la compra del libro: {descuento1}")
        pregunta2 = int(input("Te nemos un cupon del 10%, Si te sabes el nombre del cupon? \n 1. Si \n 2. No \n Tu respuesta es: "))
        if(pregunta2 == 1):
            escribir_cupon = input("Cual es el cupon? ")
            if(escribir_cupon == cupon):
                print(f"Felicidades tienes otro descuento en tu libro: \n El total de tu compra es: {descuento2} ")
            else:
                print(f"Este es el total de tu compra: {descuento1}")
        else:
            print(f"Este es el total de tu compra: {descuento1}")
    else:
        print(f"Esta bien, el descuento no aplica para ti... \n Esta es la comprar total de tu libro: {libro}")

    while True:
            try:
                info = int(input("Quieres seguir pidiendo otro libro? \n 1. Si \n 2. No \nTu respuesta es: "))
                break
            except ValueError:
                print("Se diligencia con numero no con letras. \n Intentemoslo otra vez...")

    if(info == 1):
        print("Seguir con el pedido....")
    else:
        print("Cerrando pedido....")
        break